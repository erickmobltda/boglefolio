#!/usr/bin/env python3
"""Rentabilidade historica de cada ativo, em reais, ao lado da referencia da mesma classe. So usa a biblioteca padrao.

  python3 ferramentas/historico.py perfil/maria/carteira.csv --mais "VWRA.L=acoes_globais" --mais "Tesouro IPCA+ 15/08/2040"

Grava historico-AAAA-MM-DD.json ao lado do CSV. Cada numero leva o endereco da fonte, para a pessoa conferir.
Fontes: Banco Central (CDI e dolar), Tesouro Nacional, CVM (fundos, pelo CNPJ do fundo) e Yahoo Finance (ETF, acao, FII; nao oficial).
Sai do computador so o codigo do ativo e as datas. Serie com defeito e recusada, e o motivo aparece no lugar do numero.
"""
import argparse, bisect, concurrent.futures, csv, datetime, functools, io, itertools, json, re, subprocess, sys, threading, time, urllib.error, urllib.parse, urllib.request, zipfile
from pathlib import Path

import carteira as c

CONGELADO = 10    # pregoes seguidos com o mesmo preco
BURACO = 15       # dias corridos sem preco
SALTO = 30        # % num dia so
VELHO = 15        # dias desde o ultimo preco
TENTATIVAS = 3
MINIMO = 90       # dias: menos que isso nao diz nada
JANELAS = (1, 3, 5)
CVM_DESDE = datetime.date(2021, 1, 1)  # antes disso a CVM so tem arquivos anuais
SERIE_CDI, SERIE_DOLAR = 12, 1         # Banco Central, sistema SGS
TESOURO_CSV = "https://www.tesourotransparente.gov.br/ckan/dataset/df56aa42-484a-4a59-8184-7676580c81e3/resource/796d2059-14e9-44e3-80c9-2d9e30b405c1/download/precotaxatesourodireto.csv"
TESOURO_PAGINA = "https://www.tesourotransparente.gov.br/ckan/dataset/taxas-dos-titulos-ofertados-pelo-tesouro-direto"
CVM_ARQUIVO = "https://dados.cvm.gov.br/dados/FI/DOC/INF_DIARIO/DADOS/inf_diario_fi_{:%Y%m}.zip"
CVM_PAGINA = "https://dados.cvm.gov.br/dataset/fi-doc-inf_diario"
TITULOS = {"tesouro_selic": "Tesouro Selic", "tesouro_ipca": "Tesouro IPCA+", "tesouro_pre": "Tesouro Prefixado", "tesouro_renda": "Tesouro Renda+ Aposentadoria Extra"}
CONTRATADOS = (c.COBERTOS_FGC | c.CREDITO_PRIVADO) - {"poupanca", "coe"}
SEM_PRECO = {"conta", "fgts", "poupanca", "coe", "capitalizacao"}
NA_BOLSA = {"etf", "acao", "fii", "bdr", "fundo_rf", "fundo_acoes", "multimercado", "ouro"}
CNPJ = re.compile(r"\d{2}\.?\d{3}\.?\d{3}/?\d{4}-?\d{2}")


class Serie:
    """Precos por dia. "brutos" sao os precos sem ajuste, para achar defeito; None em fonte oficial."""
    def __init__(self, nome, fonte, oficial, precos, url, moeda="BRL", brutos=None, desdobrou=()):
        self.nome, self.fonte, self.oficial, self.url, self.moeda, self.desdobrou = nome, fonte, oficial, url, moeda, set(desdobrou)
        self.precos, self.brutos = dict(sorted(precos.items())), brutos
        self.dias = list(self.precos)

    def em(self, dia, folga=10):
        """(dia, preco) do ultimo preco ate esse dia. None se nao houver um recente."""
        i = bisect.bisect_right(self.dias, dia) - 1
        return (self.dias[i], self.precos[self.dias[i]]) if i >= 0 and (dia - self.dias[i]).days <= folga else None

    def defeito(self, de, ate, hoje):
        """Por que a serie nao serve entre essas datas. None se serve."""
        if (hoje - self.dias[-1]).days > VELHO: return f"o último preço é de {self.dias[-1]:%d/%m/%Y}"
        if self.brutos is None: return None
        trecho = [(d, self.brutos[d], self.precos[d]) for d in self.dias if de - datetime.timedelta(BURACO) <= d <= ate]
        for preco, grupo in itertools.groupby(trecho, key=lambda x: round(x[1], 4)):
            grupo = list(grupo)
            if len(grupo) >= CONGELADO: return f"o preço ficou parado de {grupo[0][0]:%d/%m/%Y} a {grupo[-1][0]:%d/%m/%Y}"
        for a, b in zip(trecho, trecho[1:]):
            if (b[0] - a[0]).days > BURACO: return f"faltam preços de {a[0]:%d/%m/%Y} a {b[0]:%d/%m/%Y}"
            if abs(b[2] / a[2] - 1) * 100 > SALTO: return f"o preço saltou {c.pct(100 * (b[2] / a[2] - 1), 0)} em {b[0]:%d/%m/%Y}, sem desdobramento registrado"
        return None


# ---- Fontes ----

def uma_vez(f):
    """Guarda o resultado, ou o erro. Quem chega durante a conta espera por ela em vez de baixar de novo."""
    feitos, trava = {}, threading.Lock()
    @functools.wraps(f)
    def g(*a):
        with trava: primeiro = a not in feitos; futuro = feitos.setdefault(a, concurrent.futures.Future())
        if primeiro:
            try: futuro.set_result(f(*a))
            except Exception as e: futuro.set_exception(e)
        return futuro.result()
    g.limpar = feitos.clear
    return g


@uma_vez
def baixar(url):
    """Tenta tres vezes: o Banco Central as vezes responde uma pagina de erro no lugar dos dados."""
    for vez in range(TENTATIVAS):
        if vez: time.sleep(vez)
        try:
            r = pedir(url)
            if "formato=json" not in url or r.lstrip()[:1] == b"[": return r
        except c.Erro as e:
            if vez == TENTATIVAS - 1 or re.search(r"respondeu 4\d\d", str(e)): raise
    raise c.Erro("a fonte respondeu algo que não são os dados")


def pedir(url):
    """O curl entra quando o Python instalado nao tem os certificados do sistema, comum no Mac."""
    pedido = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(pedido, timeout=60) as r: return r.read()
    except urllib.error.HTTPError as e: raise c.Erro(f"a fonte respondeu {e.code}") from None
    except (urllib.error.URLError, OSError):
        try: return subprocess.run(["curl", "-sSfL", "-m", "60", "-A", "Mozilla/5.0", url], capture_output=True, check=True).stdout
        except (OSError, subprocess.CalledProcessError): raise c.Erro("não consegui falar com a fonte") from None


def do_bc(serie, de, ate):
    """O Banco Central entrega ate 10 anos de serie diaria por pedido."""
    pontos = {}
    while de <= ate:
        fim = min(ate, de.replace(year=de.year + 9, day=min(de.day, 28)))
        dados = json.loads(baixar(f"https://api.bcb.gov.br/dados/serie/bcdata.sgs.{serie}/dados?formato=json&dataInicial={de:%d/%m/%Y}&dataFinal={fim:%d/%m/%Y}"))
        pontos.update({datetime.datetime.strptime(x["data"], "%d/%m/%Y").date(): float(x["valor"]) for x in dados}); de = fim + datetime.timedelta(1)
    return pontos


def cdi(de, ate):
    """O CDI como se fosse um preco. A calculadora do Banco Central da o mesmo numero."""
    precos, v = {}, 1.0
    for dia, taxa in sorted(do_bc(SERIE_CDI, de, ate).items()): precos[dia] = v; v *= 1 + taxa / 100
    if precos: precos[max(precos) + datetime.timedelta(1)] = v
    calculadora = "https://www3.bcb.gov.br/CALCIDADAO/publico/corrigirPeloCDI.do?method=corrigirPeloCDI&aba=5&dataInicial={:%d/%m/%Y}&dataFinal={:%d/%m/%Y}&valorCorrecao=100,00&percentualCorrecao=100,00"
    return Serie("CDI", "Banco Central", True, precos, calculadora.format)


def do_yahoo(codigo, de, ate):
    epoca = lambda d: int(datetime.datetime(d.year, d.month, d.day, tzinfo=datetime.timezone.utc).timestamp())
    simbolo = urllib.parse.quote(codigo)
    r = json.loads(baixar(f"https://query1.finance.yahoo.com/v8/finance/chart/{simbolo}?period1={epoca(de)}&period2={epoca(ate) + 86400}&interval=1d&events=div%7Csplit"))["chart"]
    if not r.get("result") or not r["result"][0].get("timestamp"): raise c.Erro("o Yahoo não tem preços desse código")
    r = r["result"][0]; fuso = r["meta"].get("gmtoffset", 0)
    dia = lambda t: datetime.datetime.fromtimestamp(t + fuso, datetime.timezone.utc).date()
    bruto = r["indicators"]["quote"][0]["close"]; ajustado = (r["indicators"].get("adjclose") or [{}])[0].get("adjclose") or bruto
    validos = [(dia(t), b, a) for t, b, a in zip(r["timestamp"], bruto, ajustado) if b and a and dia(t) <= ate]
    if not validos: raise c.Erro("o Yahoo não tem preços desse código")
    pagina = lambda x, y: f"https://finance.yahoo.com/quote/{simbolo}/history/?period1={epoca(x)}&period2={epoca(y) + 86400}"
    return Serie(re.sub(r"\.(SA|L)$", "", codigo), "Yahoo Finance", False, {d: a for d, _, a in validos}, pagina, r["meta"]["currency"], {d: b for d, b, _ in validos})


@uma_vez
def titulos():
    """{(nome, vencimento): {dia: preco de venda}} de todos os titulos do Tesouro Direto."""
    todos, br = {}, lambda t: datetime.datetime.strptime(t, "%d/%m/%Y").date()
    for l in csv.DictReader(io.StringIO(baixar(TESOURO_CSV).decode("latin-1")), delimiter=";"):
        try: preco = float(l["PU Venda Manha"].replace(",", "."))
        except (KeyError, ValueError, AttributeError): continue
        if preco > 0: todos.setdefault((l["Tipo Titulo"], br(l["Data Vencimento"])), {})[br(l["Data Base"])] = preco
    return todos


def do_tesouro(codigo):
    m = re.fullmatch(r"(Tesouro .+?) (\d\d/\d\d/\d{4}|\d{4}-\d\d-\d\d)", codigo.strip())
    if not m: raise c.Erro('escreva como "Tesouro IPCA+ 15/08/2040"')
    nome, vence = m[1], c.data(m[2])
    if "semestrais" in c.simples(nome): raise c.Erro("paga juros semestrais, e o preço sozinho não conta os cupons")
    precos = next((p for (n, v), p in titulos().items() if c.simples(n) == c.simples(nome) and v == vence), None)
    if not precos: raise c.Erro("o Tesouro não tem esse título e vencimento")
    return Serie(f"{nome} {vence.year}", "Tesouro Nacional", True, precos, lambda x, y: TESOURO_PAGINA)


def ref_ipca(de, hoje):
    """O IPCA+ sem cupom que ja existia no comeco do periodo e vence mais perto de daqui a 10 anos."""
    servem = [v for (n, v), p in titulos().items() if n == "Tesouro IPCA+" and v > hoje and min(p) <= de and (hoje - max(p)).days <= VELHO]
    return do_tesouro(f"Tesouro IPCA+ {min(servem, key=lambda v: abs((v - hoje).days - 3650)):%d/%m/%Y}") if servem else None


def da_cvm(cnpj, dias, hoje):
    """So os meses que interessam: cada arquivo tem perto de 10 MB."""
    n = re.sub(r"\D", "", cnpj); escrito = f"{n[:2]}.{n[2:5]}.{n[5:8]}/{n[8:12]}-{n[12:]}".encode(); precos = {}
    def mes(dia):
        with zipfile.ZipFile(io.BytesIO(baixar(CVM_ARQUIVO.format(dia)))) as z:
            for linha in z.read(z.namelist()[0]).splitlines():
                if escrito in linha:
                    p = linha.decode("latin-1").split(";"); precos[datetime.date.fromisoformat(p[-7])] = float(p[-5])
    um_antes = lambda d: d.replace(day=1) - datetime.timedelta(1)
    meses = {d.replace(day=1) for d in dias if d >= CVM_DESDE} | ({um_antes(hoje).replace(day=1)} if hoje.day < 8 else set())
    with concurrent.futures.ThreadPoolExecutor(4) as fila: list(fila.map(mes, meses))
    try: mes(hoje.replace(day=1))
    except c.Erro: pass  # no comeco do mes o arquivo ainda nao existe
    if not precos: raise c.Erro("a CVM não tem cotas desse CNPJ")
    return Serie(cnpj, "CVM", True, precos, lambda x, y: CVM_PAGINA)


# ---- Conta ----

def codigo_de(p):
    """O codigo do ativo na fonte. A coluna codigo do CSV manda; sem ela, tenta pelo nome e pelo tipo."""
    if p.get("codigo"): return p["codigo"]
    nome = str(p["ativo"]).strip().upper()
    if p["tipo"] in TITULOS and p.get("vencimento"):
        titulo = "Tesouro Educa+" if "educa" in c.simples(nome) else TITULOS[p["tipo"]]
        return f"{titulo}{' com Juros Semestrais' if re.search(r'semestr|ntn-b(?! principal)|ntn-f', c.simples(nome)) else ''} {p['vencimento']:%d/%m/%Y}"
    if p["tipo"] in NA_BOLSA and (re.fullmatch(r"[A-Z]{4}\d{1,2}", nome) or p["moeda"] == "USD" and re.fullmatch(r"[A-Z]{1,5}([.-][AB])?", nome)): return nome.replace(".", "-")
    return ""


def no_yahoo(codigo):
    return codigo + ".SA" if re.fullmatch(r"[A-Z]{4}\d{1,2}", codigo) else codigo


def anos_antes(dia, n):
    return dia.replace(year=dia.year - n, day=min(dia.day, 28) if dia.month == 2 else dia.day)


def rendeu(serie, de, ate, dolar, hoje):
    """Retorno em reais entre duas datas, com tudo o que a pessoa precisa para conferir. Erro com o motivo se nao der.
    dolar e uma funcao: quem esta em reais nao depende de o cambio ter chegado."""
    a, b = serie.em(de), serie.em(ate)
    if not a: raise c.Erro(f"só há preços a partir de {serie.dias[0]:%d/%m/%Y}")
    if not b: raise c.Erro(f"o último preço é de {serie.dias[-1]:%d/%m/%Y}")
    motivo = serie.defeito(a[0], b[0], hoje)
    if motivo: raise c.Erro(motivo)
    if serie.moeda not in ("BRL", "USD"): raise c.Erro(f"a série está em {serie.moeda}, e aqui só há câmbio do dólar")
    cambio = [1.0, 1.0] if serie.moeda == "BRL" else [dolar().em(x[0])[1] for x in (a, b)]
    vezes, anos = b[1] * cambio[1] / (a[1] * cambio[0]), (b[0] - a[0]).days / 365.25
    return {"nome": serie.nome, "fonte": serie.fonte, "oficial": serie.oficial, "url": serie.url(a[0], b[0]), "de": str(a[0]), "ate": str(b[0]), "anos": round(anos, 2),
            "total": round(100 * (vezes - 1), 1), "ao_ano": round(100 * (vezes ** (1 / anos) - 1), 1) if anos > 1.1 else None,
            "precos": [round(a[1], 4), round(b[1], 4)], "moeda": serie.moeda, "dolar": [round(x, 4) for x in cambio] if serie.moeda != "BRL" else None}


def referencias(classe, de, buscar, hoje):
    """A primeira e a da mesma classe, usada no desempate. O CDI aparece sempre."""
    primeira = {"acoes_brasil": lambda: buscar("BOVA11.SA"), "ipca": lambda: ref_ipca(de, hoje), **dict.fromkeys(c.DE_FORA, lambda: buscar("VT"))}.get(classe)
    achadas = []
    for f in (primeira, lambda: buscar("CDI")):
        try: achadas.append(f and f())
        except c.Erro: pass  # sem a referencia, o numero do ativo ainda vale
    return [x for x in achadas if x]


def historico(posicoes, mais=(), hoje=None):
    hoje = hoje or datetime.date.today()
    unicos = {}
    for p in posicoes:  # varias compras do mesmo ativo: conta da primeira
        u = unicos.setdefault(p["ativo"], {**p, "codigo": codigo_de(p)})
        if p["data_compra"] and (not u["data_compra"] or p["data_compra"] < u["data_compra"]): u["data_compra"] = p["data_compra"]
    for x in mais:
        codigo, _, classe = x.partition("=")
        if classe and classe not in c.CLASSES: raise c.Erro(f"--mais {x}: a classe precisa ser uma de {', '.join(c.CLASSES)}")
        unicos.setdefault(codigo, {"ativo": codigo, "codigo": codigo, "tipo": "", "classe": classe, "data_compra": None})
    compras = [u["data_compra"] for u in unicos.values() if u["data_compra"]]
    inicio = min([anos_antes(hoje, max(JANELAS))] + compras) - datetime.timedelta(20)
    fixas = {"CDI": lambda: cdi(inicio, hoje), "dolar": lambda: Serie("Dolar", "Banco Central", True, do_bc(SERIE_DOLAR, inicio, hoje), lambda x, y: "")}

    @uma_vez
    def buscar(codigo):
        if codigo in fixas: return fixas[codigo]()
        if CNPJ.fullmatch(codigo): return da_cvm(codigo, [anos_antes(hoje, n) for n in JANELAS] + [u["data_compra"] for u in unicos.values() if u["codigo"] == codigo and u["data_compra"]], hoje)
        if codigo.lower().startswith("tesouro"): return do_tesouro(codigo)
        return do_yahoo(no_yahoo(codigo), inicio, hoje - datetime.timedelta(1))  # o preco de hoje ainda muda

    def um(u):
        r = {"codigo": u["codigo"], "aviso": None, "leva_ate_vencer": u["tipo"] in TITULOS or u["tipo"] in CONTRATADOS, "periodos": {}, "faltam": {}}
        if u["tipo"] in CONTRATADOS: return {**r, "aviso": "Vale a taxa contratada, se você levar até o fim"}
        if u["tipo"] in SEM_PRECO: return r
        if not u["codigo"]: return {**r, "aviso": "Sem código de bolsa nem CNPJ do fundo para pesquisar"}
        try: serie = buscar(u["codigo"])
        except c.Erro as e: return {**r, "aviso": f"Sem histórico confiável: {e}"}
        except (ValueError, KeyError, IndexError, zipfile.BadZipFile): return {**r, "aviso": "Sem histórico confiável: a fonte mudou de formato"}
        ate = serie.dias[-1]
        for nome, de in [("compra", u["data_compra"])] + [(str(n), anos_antes(ate, n)) for n in JANELAS]:
            if not de: continue
            if (ate - de).days < MINIMO: r["faltam"][nome] = "menos de 3 meses, não diz nada"; continue
            try: r["periodos"][nome] = {**rendeu(serie, de, ate, lambda: buscar("dolar"), hoje), "refs": []}
            except c.Erro as e: r["faltam"][nome] = str(e); continue
            for ref in referencias(u["classe"], de, buscar, hoje):
                if ref.nome == serie.nome: continue
                try: r["periodos"][nome]["refs"].append(rendeu(ref, datetime.date.fromisoformat(r["periodos"][nome]["de"]), ate, lambda: buscar("dolar"), hoje))
                except c.Erro: pass
        if not r["periodos"]: r["aviso"] = "Sem histórico confiável: " + next(iter(r["faltam"].values()), "sem período para medir")
        return r

    with concurrent.futures.ThreadPoolExecutor(8) as fila:
        ativos = dict(zip(unicos, fila.map(um, unicos.values())))
    return {"data": str(hoje), "ativos": ativos}


def mostrar(h):
    celula = lambda x: "–" if x is None else f"{c.pct(x['total'], 0)}" + ("" if x["ao_ano"] is None else f" ({c.pct(x['ao_ano'])} ao ano)")
    linhas = []
    for nome, a in h["ativos"].items():
        for k, x in a["periodos"].items():
            linhas.append((nome, f"desde {x['de']}" if k == "compra" else f"{k} ano(s)", celula(x), "; ".join(f"{r['nome']} {celula(r)}" for r in x["refs"]), x["fonte"]))
    c.tabela("Rentabilidade em reais, antes do imposto", ("Ativo", "Periodo", "Rendeu", "Referencias no mesmo periodo", "Fonte"), linhas)
    c.tabela("Sem historico", ("Ativo", "Motivo"), [(n, a["aviso"]) for n, a in h["ativos"].items() if a["aviso"]])
    print("\nServe para comparar dentro da mesma classe. Retorno passado nao preve o futuro, e nao decide quanto por em cada classe.")


def principal(argv=None):
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("arquivo", help="o CSV da carteira"); a.add_argument("--mais", action="append", default=[], help="codigo de um ativo que a pessoa ainda nao tem, com =classe para ganhar a referencia certa")
    a.add_argument("--milhar", choices=".,"); a.add_argument("--saida", help="onde gravar o JSON")
    o = a.parse_args(argv)
    posicoes, erros, _ = c.ler(o.arquivo, o.milhar)
    if erros: raise c.Erro("corrija a carteira antes:\n  " + "\n  ".join(erros))
    h = historico(posicoes, o.mais); destino = Path(o.saida) if o.saida else Path(o.arquivo).with_name(f"historico-{h['data']}.json")
    destino.touch(mode=0o600); destino.write_text(json.dumps(h, ensure_ascii=False, indent=1), encoding="utf-8")
    mostrar(h); print(f"\nGravado em: {destino}")


if __name__ == "__main__":
    try: principal()
    except (c.Erro, FileNotFoundError) as e: sys.exit(f"ERRO: {e}")
