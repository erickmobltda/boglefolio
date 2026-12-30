#!/usr/bin/env python3
"""Tira os dados pessoais do PDF da declaracao de IR, no proprio computador, antes que qualquer IA o leia.

  python3 ferramentas/declaracao.py maria              # limpa o PDF e abre o resultado para a pessoa conferir
  python3 ferramentas/declaracao.py maria --aprovado   # so depois do ok dela: libera o texto limpo para leitura
  python3 ferramentas/declaracao.py maria --descartar  # apaga o texto limpo

O PDF fica em perfil/maria/declaracao/, pasta que .claude/settings.json proibe o Claude de abrir.
Este comando so escreve na tela contagens, nunca o conteudo. Usa o pdftotext (pacote Poppler), que nao acessa a internet.
Na duvida, tira: a pessoa confere o que ficou.
"""
import argparse, collections, os, re, shutil, subprocess, sys
from pathlib import Path

import carteira as c
import perfis

CONFERIR = "para-conferir.txt"
AVISO = """CONFIRA ANTES DE LIBERAR
========================
Este texto ainda esta SO NO SEU COMPUTADOR. O Claude nao leu nada daqui.

1. Leia ate o fim. O que esta entre [colchetes] foi retirado pelo programa.
2. Sobrou algo que voce nao quer mostrar? Apague e SALVE o arquivo.
3. Volte para a conversa e responda a pergunta.

"""
# Titulos das fichas, sem acento. True: fica, depois de limpa. False: sai inteira.
FICHAS = [(re.compile(t), fica) for t, fica in (
    (r"IDENTIFICACAO DO (CONTRIBUINTE|DECLARANTE)", False), (r"DEPENDENTES?$", True), (r"ALIMENTANDOS?$", False),
    (r"REND(IMENTOS|\.) TRIB(UTAVEIS|\.).*PESSOAS? (JURIDICA|FISICA)", True), (r"REND(IMENTOS|\.) TRIB(UTAVEIS|\.).*PJ", True),
    (r"RENDIMENTOS ISENTOS", True), (r"RENDIMENTOS SUJEITOS", True), (r"RENDIMENTOS RECEBIDOS ACUMULADAMENTE", True),
    (r"IMPOSTO PAGO", True), (r"(RELACAO DE )?PAGAMENTOS EFETUADOS", True), (r"(RELACAO DE )?DOACOES", False),
    (r"(DECLARACAO DE )?BENS E DIREITOS$", True), (r"DIVIDAS E ONUS", True), (r"(INFORMACOES DO )?(ESPOLIO|INVENTARIANTE|CONJUGE)", False),
    (r".*ATIVIDADE RURAL", False), (r".*GANHOS? DE CAPITAL", True), (r"RENDA VARIAVEL", True), (r".*APLICACOES FINANCEIRAS.*EXTERIOR", True), (r"RESUMO", True))]
DENTRO_DO_RESUMO = "REND|IMPOSTO PAGO|DOACOES|BENS|DIVIDAS|DEPENDENTE"  # ali sao subtitulos, e nao fichas
DINHEIRO = r"-?\d{1,3}(?:\.\d{3})*,\d{2}\b"
CPF, CNPJ = r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b", r"\b\d{2}\.\d{3}\.\d{3}/\d{4}-\d{2}\b"
PALAVRA = r"[^\W\d_][\w'.]*"
NOME = rf"{PALAVRA}(?: {PALAVRA}){{1,6}}"
SEGUE = r"FINANC|ADQUIR|COMPR|VENDID|VALOR|PAG[OAU]|PARCEL|SALDO|QUIT|ENTRADA|CONFORME|BEM OU DIREITO|DATA DE|AREA"  # daqui em diante ja e outro assunto
FIM = rf"(?=\s{{2,}}|[;|]|\s*\b(?:{SEGUE})|\s*$)"
CAMPOS = [  # rotulo do formulario: tira o valor ate a proxima coluna
    ("endereço", r"LOGRADOURO|ENDERECO|COMPLEMENTO|COMP\.?|BAIRRO(?:/DISTRITO)?|MUNICIPIO|CIDADE|CEP|N[ºO°]\.?|NUMERO"),
    ("registro", r"MATRICULA|NOME DO CARTORIO|CARTORIO|INSCRICAO MUNICIPAL(?: \(IPTU\))?|IPTU|RENAVAM|NIRF|CIB|CEI|CNO|REGISTRO(?: DE EMBARCACAO| DE AERONAVE)?|APOLICE|CONTRATO"),
    ("conta", r"AGENCIA(?: \(SEM DV\))?|CONTA(?: CORRENTE| POUPANCA| DE PAGAMENTO)?|DV"),
    ("contato", r"TELEFONE|CELULAR|DDD/TELEFONE|DDD/CELULAR|E-?MAIL"), ("nome", r"NOME(?: DO [A-Z]+)?|TITULAR DA CONTA|CONJUGE")]
ROTULO = "|".join(r for _, r in CAMPOS) + r"|UF|PAIS|AREA TOTAL|DATA DE AQUISICAO|REGISTRAD[OA] NO CARTORIO|CNPJ[\w ]*|CPF[\w ]*|BANCO|CODIGO|BEM OU DIREITO PERTENCENTE AO?"
RUA = r"\b(?:RUA|R\.|AV\.?|AVENIDA|ALAMEDA|AL\.|TRAVESSA|TV\.|RODOVIA|ROD\.|ESTRADA|PRACA|LARGO|VILA|APTO\.?|APT\.?|AP\.|APARTAMENTO|EDIFICIO|ED\.|CONDOMINIO|COND\.|RESIDENCIAL|QUADRA|LOTE|CASA NA|SITUAD[OA]|LOCALIZAD[OA])(?=\s)"
QUEM = r"\b(?:SRA?\.?|CONJUGE|ESPOS[AO]|MARIDO|FILH[AO]|MAE|PAI|IRMA[O]?|PROPRIETARI[OA]|VENDEDORA?|COMPRADORA?|CONJUNTA COM|JUNTO COM|EM NOME DE|(?:ADQUIRID|COMPRAD)[OA]S? (?:DE|DO|DA)|(?:VENDID|DOAD)[OA]S? (?:A|AO|PARA|POR)|EMPRESTIMO (?:A|AO|PARA|DE)|HERANCA DE|DOACAO DE)\s+"
COMUNS = set("banco brasil caixa tesouro selic nacional sul norte itau bradesco santander fundo".split())  # sobrenome igual a uma destas nao some do texto inteiro


def sem_acento(t):
    """Maiusculas sem acento, com o mesmo tamanho: a posicao de cada letra nao muda."""
    return "".join((c.simples(x) or x)[:1].upper() if x.strip() else x for x in t)


class Limpeza:
    def __init__(self): self.conta, self.nomes, self.empresas = collections.Counter(), [], {}

    def tira(self, padrao, marca, texto, grupo=0, se=lambda m: True):
        """Troca pelo [marca] o que o padrao achar. Procura sem acento, corta no original."""
        saida, fim = [], 0
        for m in re.finditer(padrao, sem_acento(texto)):
            a, b = m.span(grupo)
            if a < fim or not texto[a:b].strip(" [].,;:-") or re.fullmatch(r"\s*\[[^\]]*\]\s*", texto[a:b]) or not se(m): continue
            saida += [texto[fim:a], f"[{marca}]"]; fim = b; self.conta[marca] += 1
        return "".join(saida) + texto[fim:]

    def aprende(self, nome):
        """Guarda um nome visto na identificacao, para tirar do documento inteiro."""
        partes = [x for x in sem_acento(nome).split() if len(x) > 2]
        if len(partes) > 1: self.nomes.append(partes)

    def linha(self, t):
        t = self.tira(r"[\w.+-]+@[\w-]+\.[\w.]+", "contato", t)
        for doc in (CPF,):  # nome colado num CPF, antes ou depois, e de uma pessoa
            t = self.tira(rf"({NOME})[\s,;:(-]*(?:CPF[\s:Nº°O.]*)?{doc}", "nome", t, 1); t = self.tira(rf"{doc} (?:- )?(?!{SEGUE})({NOME})", "nome", t, 1)
        t = self.tira(CPF, "CPF", t); t = self.tira(CNPJ, "CNPJ", t)
        for marca, rotulo in CAMPOS: t = self.tira(rf"\b(?:{rotulo})\s*:\s*(\S.*?)(?=\s{{2,}}|\s+(?:{ROTULO})\s*:|\s*$)", marca, t, 1)
        t = self.tira(rf"{RUA}.*?{FIM}", "endereço", t)
        t = self.tira(rf"{QUEM}({PALAVRA}(?: {PALAVRA}){{0,6}}?)(?=\s{{2,}}|\s*[,;.\d(\[-]|\s*$|\s+(?:CPF\b|EM\b|NO\b|NA\b|POR\b|{SEGUE}))", "nome", t, 1)
        t = self.tira(r"\b(?:AG(?:ENCIA|\.)?|CONTA(?: CORRENTE| POUPANCA)?|C/C|CC|C\.C\.)[\s:.NOº°-]*(\d[\d.\-/X]*)", "conta", t, 1)
        t = self.tira(r"\b[A-Z]{3}[- ]?\d[A-Z\d]\d{2}\b", "placa", t)
        for partes in self.nomes:
            t = self.tira(r"\b" + r"\s+(?:D[AEO]S?\s+|E\s+)?".join(map(re.escape, partes)) + r"\b", "nome", t)
            for x in partes:
                if len(x) > 3 and x.lower() not in COMUNS: t = self.tira(rf"\b{re.escape(x)}\b", "nome", t)
        solto = lambda m: len(re.sub(r"\D", "", m[0])) >= 6 and not re.fullmatch(rf"{DINHEIRO}|\d\d/\d\d/\d{{4}}|\d{{1,3}}(\.\d{{3}})+|\d+,\d+", m[0])
        return self.tira(r"\d[\d.,/-]*\d", "número", t, se=solto)


def titulo(linha):
    """(nome da ficha, fica?) se a linha for o titulo de uma ficha."""
    t = re.sub(r"\s*\(.*", "", re.sub(r"\s+", " ", sem_acento(linha))).strip(" :-")
    if not t or re.search(r"\d", t): return None
    return next(((t, fica) for padrao, fica in FICHAS if padrao.match(t)), None)


def fichas(texto):
    """[(titulo, fica?, linhas)]. O que vem antes da primeira ficha e o cabecalho."""
    partes = [("", False, [])]
    for linha in texto.replace("\f", "\n").splitlines():
        t = titulo(linha)
        if t and partes[-1][0].startswith("RESUMO") and re.match(DENTRO_DO_RESUMO, t[0]): t = None
        if t and t[0] != partes[-1][0]: partes.append((*t, []))
        elif not t: partes[-1][2].append(linha.rstrip())
    return partes


def bens(linhas, limpeza):
    """Junta a descricao de cada bem, que o PDF quebra em varias linhas, e separa os dois valores."""
    itens = []
    for l in filter(str.strip, linhas):
        novo = re.match(r"\s*(\d\d)\s+(\d\d)?\s*(?=\S)", l); valores = re.findall(rf"(?<=\s\s)({DINHEIRO})", l)
        texto = re.sub(rf"\s{{2,}}{DINHEIRO}", "", l)
        if (novo and valores) or not itens: itens.append([[], []])
        itens[-1][0].append(("  " if re.search(rf"\b(?:{ROTULO})\s*:", sem_acento(texto)) else " ") + texto.strip()); itens[-1][1] += valores  # texto corrido segue na outra linha; campo do formulario nao
    return [" | ".join([limpeza.linha("".join(t).strip())] + v) for t, v in itens]


def limpar(texto):
    """Devolve (texto limpo, contagem do que saiu, fichas que ficaram, ano). Recusa o que nao reconhece."""
    partes, limpeza = fichas(texto), Limpeza()
    ficaram = [t for t, fica, _ in partes if fica]
    if len(set(ficaram)) < 3 or not any(re.match("RESUMO|.*BENS E DIREITOS|REND", t) for t in ficaram):
        raise c.Erro("nao reconheci as fichas da declaracao, entao nao gravei nada. O PDF e o da declaracao completa, e nao o do recibo?")
    ident = "\n".join("\n".join(l) for t, _, l in partes if not t or t.startswith("IDENTIFICACAO")); plano = sem_acento(ident)
    for m in re.finditer(r"\bNOME(?: SOCIAL| DO CONJUGE)?\s*:\s*(\S.*?)(?=\s{2,}|\s+CPF|$)", plano, re.M): limpeza.aprende(m[1])
    dep = [l for t, _, linhas in partes if re.match("DEPENDENTE|ALIMENTANDO", t) for l in linhas]
    for l in dep:
        m = re.match(rf"\s*(?:\d\d\s+)?({NOME})", sem_acento(l))
        if m and re.search(r"\d\d/\d\d/\d{4}|" + CPF, l): limpeza.aprende(m[1])
    acha = lambda padrao: (re.search(padrao, plano) or [None, None])[1]
    ano, nasceu = acha(r"EXERCICIO\s*:?\s*(20\d\d)"), acha(r"NASCIMENTO\s*:?\s*\d\d/\d\d/(\d{4})")
    ocupacao = acha(r"NATUREZA DA OCUPACAO *: *([^ ].*?)(?:  |$|\n)")
    saida = [f"DECLARACAO DE {ano or '(ano nao encontrado)'}, sobre a renda de {acha(r'ANO-CALENDARIO:?.{0,3}(20[0-9][0-9])') or 'o ano anterior'}",
             f"Nascimento: {nasceu or '-'} | Estado: {acha(r'UF *: *([A-Z][A-Z])') or '-'} | Ocupacao: {limpeza.linha(ocupacao or '-')}"]
    for t, fica, linhas in partes:
        if not fica: continue
        linhas = [l for l in linhas if l.strip() and not re.match(r"\s*(NOME|CPF)\s*:|\s*PAGINA \d", sem_acento(l))]  # topo e rodape de cada pagina
        saida += ["", f"## {t}"]
        if t.startswith("DEPENDENTE"):
            for l in linhas:
                m = re.match(r"\s*(\d\d)?\s*.*?\d\d/\d\d/(\d{4})", l)
                if m: saida.append(f"Dependente, codigo {m[1] or '?'}, nascido em {m[2]}"); limpeza.conta["nome"] += 1
                elif re.search(DINHEIRO, l): saida.append(limpeza.linha(l))
        elif "BENS E DIREITOS" in t: saida += bens(linhas, limpeza)
        else:
            for l in linhas:
                if "JURIDICA" in t:  # a empresa em que a pessoa trabalha nao muda a analise
                    m = re.search(rf"(\S.*?)\s+{CNPJ}", l)
                    if m: n = limpeza.empresas.setdefault(m[1], len(limpeza.empresas) + 1); l = l.replace(m[1], f"[empresa {n}]", 1); limpeza.conta["empresa"] += 1
                if "PAGAMENTOS" in t:  # clinica, medico, escola: o codigo do pagamento basta. Fica so quem recebe a previdencia (36 a 38)
                    m = re.match(rf"\s*(\d\d)\s+(\S.*?)\s+(?:{CPF}|{CNPJ})", l)
                    if m and m[1] not in ("36", "37", "38"): l = l[:m.start(2)] + "[quem recebeu]" + l[m.end(2):]; limpeza.conta["quem recebeu"] += 1
                if t.startswith("RESUMO") and re.search(r"\b(BANCO|AGENCIA|CONTA)\b.*\d", sem_acento(l)): limpeza.conta["conta"] += 1; continue
                saida.append(limpeza.linha(l))
    limpo = "\n".join(saida) + "\n"
    sobrou = re.search(rf"{CPF}|{CNPJ}", limpo) or any(" ".join(n) in sem_acento(limpo) for n in limpeza.nomes)
    if sobrou: raise c.Erro("a limpeza deixou passar um CPF, CNPJ ou nome, entao nao gravei nada")
    return limpo, dict(limpeza.conta), list(dict.fromkeys(ficaram)), ano


def ler_pdf(pdf):
    if not shutil.which("pdftotext"): raise c.Erro("FALTA o pdftotext (pacote Poppler). Veja .claude/skills/analisar-carteira/instalar.md")
    r = subprocess.run(["pdftotext", "-layout", "-enc", "UTF-8", str(pdf), "-"], capture_output=True)
    texto = r.stdout.decode("utf-8", "replace")
    if r.returncode or len(texto.strip()) < 200: raise c.Erro("nao consegui ler texto neste PDF. Ele tem senha, ou e uma foto? Baixe de novo em gov.br, Meu Imposto de Renda, Copia da Declaracao")
    return texto


def abrir(caminho):
    """Abre no programa padrao do computador. Devolve False se nao der."""
    try:
        if sys.platform == "win32": os.startfile(caminho); return True
        comando = ["open", "-t"] if sys.platform == "darwin" and caminho.is_file() else ["open"] if sys.platform == "darwin" else ["xdg-open"]
        return subprocess.run([*comando, str(caminho)], capture_output=True).returncode == 0
    except OSError: return False


def principal(argv=None):
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("nome"); g = a.add_mutually_exclusive_group()
    g.add_argument("--aprovado", action="store_true", help="so depois do ok da pessoa"); g.add_argument("--descartar", action="store_true")
    o = a.parse_args(argv)
    pessoa = perfis.existente(o.nome); pasta = pessoa / "declaracao"; conferir = pasta / CONFERIR
    mostra = lambda p: p.relative_to(perfis.PERFIS.parent)
    if o.aprovado or o.descartar:
        if not conferir.is_file(): raise c.Erro("nao ha texto para conferir. Rode sem opcoes antes")
        if o.descartar: conferir.unlink(); print("Texto limpo apagado. O PDF continua na pasta."); return
        texto = conferir.read_text(encoding="utf-8").replace(AVISO, "")
        destino = pessoa / f"declaracao-{(re.search(r'DECLARACAO DE (20[0-9]{2})', texto) or ['', 'sem-ano'])[1]}.txt"
        destino.touch(mode=0o600); destino.write_text(texto, encoding="utf-8"); conferir.unlink()
        print(f"Liberado para leitura: {mostra(destino)}"); return
    pasta.mkdir(mode=0o700, exist_ok=True)
    pdfs = [x for x in pasta.iterdir() if x.suffix.lower() == ".pdf"]
    if len(pdfs) != 1:  # sem dizer os nomes: eles costumam trazer o CPF
        abrir(pasta); print(f"{'SEM PDF' if not pdfs else 'MAIS DE UM PDF'} em {mostra(pasta)}/. Abri a pasta: peca para a pessoa deixar ali so o PDF da ultima declaracao."); return
    limpo, conta, ficaram, ano = limpar(ler_pdf(pdfs[0]))
    conferir.touch(mode=0o600); conferir.write_text(AVISO + limpo, encoding="utf-8")
    print(f"Declaracao de {ano or '(ano nao encontrado)'} limpa, so neste computador. Retirado: " + ", ".join(f"{n} {k}" for k, n in sorted(conta.items())) + f".\nFichas que ficaram: {len(ficaram)}.")
    print("Abri o texto para a pessoa conferir." if abrir(conferir) else f"Nao consegui abrir. Peca para a pessoa abrir {mostra(conferir)}")
    print("NAO leia esse arquivo. Pergunte se ela aprova; so entao rode com --aprovado.")


if __name__ == "__main__":
    try: principal()
    except (c.Erro, OSError) as e: sys.exit(f"ERRO: {e}")
