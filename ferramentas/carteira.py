#!/usr/bin/env python3
"""Contas da skill analisar-carteira. Le perfil/maria/carteira.csv; so usa a biblioteca padrao.

  python3 ferramentas/carteira.py resumo perfil/maria/carteira.csv --cambio USD=5.40 --gasto 9000 --cdi 13.65 --ipca 5 --meta acoes_globais=50,acoes_brasil=10,ipca=40
  python3 ferramentas/carteira.py aporte perfil/maria/carteira.csv --valor 3000 --meses 6 --meta ...
  python3 ferramentas/carteira.py imposto --renda 240000 --inss 11400 --dependentes 1 --educacao 9000 --saude 5000 --pgbl 0
  python3 ferramentas/carteira.py queda --patrimonio 450000 --acoes 40,55,60
  python3 ferramentas/carteira.py troca --valor 80000 --custo 50000 --aliquota 15 --taxa-atual 2 --taxa-nova 0.3
  python3 ferramentas/carteira.py meta --gasto 10000 --outras-rendas 4000 --retirada 3.5 --patrimonio 300000 --aporte 3000 --anos 20 --anos-sem-renda 5

O formato do CSV esta em perfil/modelo-carteira.csv. Aliquotas de imposto nao ficam aqui: saem de brasil/regras-2027.md.
"""
import argparse, collections, csv, datetime, io, json, math, re, sys, unicodedata
from pathlib import Path

REGRAS = Path(__file__).resolve().parent.parent / "brasil/regras-2027.md"

# Iguais aos da base; teste_carteira.py acusa se brasil/ mudar.
LIMITE_FGC = 250_000        # brasil/renda-fixa.md
LIMITE_HERANCA_EUA = 60_000  # brasil/investir-no-exterior.md, em dolares
FAIXA = 5                   # brasil/carteiras-modelo.md, pontos de distancia da meta
CUSTODIA_TESOURO = 0.20     # brasil/renda-fixa.md, % ao ano (fonte secundaria)
ISENTO_CUSTODIA_SELIC = 10_000
QUEDA_ACOES, QUEDA_IPCA = 50, 20  # brasil/carteiras-modelo.md e brasil/renda-fixa.md

OBRIGATORIAS = ("ativo", "tipo", "valor", "onde")
OPCIONAIS = ("moeda", "custo", "data_compra", "taxa_adm", "indexador", "taxa", "vencimento", "emissor", "liquidez", "objetivo", "classe", "domicilio", "cambio_compra", "codigo")
# tipo: classe que ele ja define ("?" = a pessoa ou o agente precisa dizer; "indexador" = depende dele)
TIPOS = {
    "tesouro_selic": "selic", "tesouro_ipca": "ipca", "tesouro_renda": "ipca", "tesouro_pre": "pre",
    "cdb": "indexador", "lci_lca": "indexador", "lc": "indexador", "lig": "indexador", "cri_cra": "indexador", "debenture": "indexador",
    "poupanca": "selic", "conta": "selic", "fgts": "outro", "fundo_rf": "selic", "multimercado": "multimercado", "fundo_acoes": "?",
    "etf": "?", "bdr": "?", "acao": "?", "fii": "fii", "ouro": "ouro", "cripto": "cripto",
    "pgbl": "?", "vgbl": "?", "previdencia_empresa": "?", "coe": "outro", "capitalizacao": "outro", "outro": "?",
}
CLASSES = ("acoes_globais", "acoes_eua", "acoes_exterior", "acoes_brasil", "ipca", "selic", "pre", "multimercado", "fii", "ouro", "cripto", "outro")
ACOES = CLASSES[:4]
DE_FORA = ACOES[:3]         # contam juntas na meta quando ela so fala em acoes_globais
INDEXADORES = {"selic": "selic", "cdi": "selic", "ipca": "ipca", "igpm": "ipca", "pre": "pre", "prefixado": "pre"}
COBERTOS_FGC = {"cdb", "lci_lca", "lc", "poupanca"}
CREDITO_PRIVADO = {"cri_cra", "debenture", "lig", "coe"}
TESOURO_COM_CUSTODIA = {"tesouro_ipca", "tesouro_pre"}
ARMADILHAS = {"poupanca", "capitalizacao"}  # COE tambem e, mas sair antes do fim custa caro
COM_TAXA = {"etf", "fundo_rf", "multimercado", "fundo_acoes", "pgbl", "vgbl", "previdencia_empresa"}
IPCA_SUPOSTO = 5.0          # brasil/renda-fixa.md, % ao ano: hipotese para trazer valores a reais de hoje
LONGO_PRAZO = {"", "aposentadoria", "longo prazo", "longo_prazo"}


class Erro(Exception):
    pass


def simples(texto):
    """Minusculas, sem acento nem espaco nas pontas."""
    return unicodedata.normalize("NFKD", str(texto or "")).encode("ascii", "ignore").decode().strip().lower()


# ---- Leitura ----

def limpa(texto):
    return re.sub(r"(R\$|US\$|\$|€|%|\s)", "", str(texto or ""))


def ambiguo(t):
    """1.234 ou 1,234: mil e tanto, ou um e pouco?"""
    return bool(re.fullmatch(r"-?[1-9]\d{0,2}[.,]\d{3}", t))


def numero(texto, milhar=None):
    """Numero escrito a brasileira ou a americana. None se vazio; Erro se invalido ou ambiguo."""
    t = limpa(texto)
    if not t: return None
    if ambiguo(t):
        if t[-4] != milhar: raise Erro(f'"{t}" e ambiguo: pode ser {t.replace(t[-4], "")} ou {t[:-4]} e pouco')
        return float(t.replace(milhar, ""))
    if "." in t and "," in t:
        decimal = max(".,", key=t.rfind)
        t = t.replace("," if decimal == "." else ".", "")
    else:
        decimal = "," if "," in t else "."
        if t.count(decimal) > 1:
            if not re.fullmatch(r"-?\d{1,3}([.,]\d{3})+", t): raise Erro(f'"{t}" nao e um numero')
            t = t.replace(decimal, "")
    try: v = float(t.replace(",", "."))
    except ValueError: raise Erro(f'"{texto}" nao e um numero') from None
    if not math.isfinite(v): raise Erro(f'"{texto}" nao e um numero')
    return v


def percentual(texto):
    """Taxa: aqui um separador so e sempre decimal, porque ninguem cobra 1.234% ao ano."""
    t = limpa(texto)
    return numero(t + "0" if ambiguo(t) else t)


def milhar_do_arquivo(valores):
    """O separador de milhar, se os numeros claros do arquivo concordarem. Senao, None."""
    sinais = set()
    for t in map(limpa, valores):
        if ambiguo(t) or not re.fullmatch(r"-?[\d.,]+", t): continue
        if "." in t and "," in t: sinais.add("." if t.rfind(",") > t.rfind(".") else ",")
        elif len(re.findall(r"[.,]", t)) > 1: sinais.add(re.search(r"[.,]", t)[0])
        elif re.search(r"[.,]", t): sinais.add("," if "." in t else ".")
    return sinais.pop() if len(sinais) == 1 else None


def data(texto):
    t = str(texto or "").strip()
    if not t: return None
    for formato in ("%Y-%m-%d", "%d/%m/%Y", "%d/%m/%y"):
        try: return datetime.datetime.strptime(t, formato).date()
        except ValueError: pass
    raise Erro(f'"{t}" nao e uma data (use AAAA-MM-DD ou DD/MM/AAAA)')


def ler(caminho, milhar=None):
    """Devolve (posicoes, erros, avisos). Com erros, as contas nao sao confiaveis: corrija antes."""
    bruto = Path(caminho).read_bytes()
    try: texto = bruto.decode("utf-8-sig")
    except UnicodeDecodeError: texto = bruto.decode("cp1252")  # Excel no Windows
    # (numero da linha no arquivo, conteudo), sem comentarios nem linhas vazias
    linhas = [(i, l) for i, l in enumerate(texto.splitlines(), 1) if l.strip(' ;,\t"') and not l.lstrip(' "').startswith("#")]
    if not linhas: raise Erro("arquivo vazio")
    sep = max(";,\t", key=linhas[0][1].count)
    colunas = [re.sub(r"\s+", "_", simples(c)) for c in next(csv.reader([linhas[0][1]], delimiter=sep))]
    faltam = [c for c in OBRIGATORIAS if c not in colunas]
    if faltam: raise Erro(f"faltam colunas obrigatorias: {', '.join(faltam)}")
    erros, avisos, posicoes = [], [], []
    estranhas = [c for c in colunas if c and c not in OBRIGATORIAS + OPCIONAIS]
    if estranhas: avisos.append(f"colunas ignoradas: {', '.join(estranhas)}")
    registros = []
    for i, l in linhas[1:]:
        celulas = next(csv.reader(io.StringIO(l), delimiter=sep))
        if len([c for c in celulas[len(colunas):] if c.strip()]):
            erros.append(f"linha {i}: ha mais celulas que colunas. Se usa virgula nos centavos, separe as colunas com ;")
            continue
        registros.append((i, dict(zip(colunas, celulas + [""] * (len(colunas) - len(celulas))))))
    milhar = milhar or milhar_do_arquivo([r.get(c, "") for _, r in registros for c in ("valor", "custo")])
    for i, r in registros:
        p = {c: str(r.get(c, "")).strip() for c in OBRIGATORIAS + OPCIONAIS}
        p["linha"] = i
        def tenta(campo, funcao, *extra):
            try: return funcao(p[campo], *extra)
            except Erro as e: erros.append(f"linha {i} ({p['ativo'] or 'sem nome'}), {campo}: {e}")
        for c in ("valor", "custo"): p[c] = tenta(c, numero, milhar)
        for c in ("taxa_adm", "taxa", "cambio_compra"): p[c] = tenta(c, percentual)
        for c in ("data_compra", "vencimento"): p[c] = tenta(c, data)
        for c in ("tipo", "indexador", "classe", "objetivo", "liquidez"): p[c] = simples(p[c])
        p["tipo"], p["classe"] = p["tipo"].replace(" ", "_"), p["classe"].replace(" ", "_")
        p["moeda"], p["domicilio"] = (p["moeda"] or "BRL").upper(), p["domicilio"].upper()
        if not p["ativo"]: erros.append(f"linha {i}: falta o ativo")
        if not p["onde"]: avisos.append(f"linha {i} ({p['ativo']}): falta onde esta")
        if p["valor"] is None and not str(r.get("valor", "")).strip(): erros.append(f"linha {i} ({p['ativo']}): falta o valor")
        elif (p["valor"] or 0) < 0: erros.append(f"linha {i} ({p['ativo']}): valor negativo. Divida vai no perfil, nao aqui")
        if p["tipo"] not in TIPOS: erros.append(f"linha {i} ({p['ativo']}): tipo \"{p['tipo']}\" desconhecido. Use: {', '.join(TIPOS)}")
        if p["classe"] and p["classe"] not in CLASSES: erros.append(f"linha {i} ({p['ativo']}): classe \"{p['classe']}\" desconhecida. Use: {', '.join(CLASSES)}")
        if p["vencimento"] and p["vencimento"] < datetime.date.today(): avisos.append(f"linha {i} ({p['ativo']}): vencimento ja passou")
        if not p["classe"]:
            padrao = TIPOS.get(p["tipo"], "?")
            if padrao == "indexador": padrao = INDEXADORES.get(p["indexador"], "?")
            if p["tipo"] == "conta" and p["moeda"] != "BRL": padrao = "outro"
            p["classe"] = padrao
        posicoes.append(p)
    return posicoes, erros, avisos


# ---- Contas ----

def em_reais(posicoes, cambio):
    """Poe valor_brl e custo_brl. O ganho em outra moeda se mede em reais, com o cambio da compra: sem ele, custo_brl fica None."""
    faltam = {p["moeda"] for p in posicoes} - {"BRL"} - set(cambio)
    if faltam: raise Erro(f"falta o cambio de {', '.join(sorted(faltam))}. Exemplo: --cambio USD=5.40")
    for p in posicoes:
        fator = 1 if p["moeda"] == "BRL" else cambio[p["moeda"]]
        p["valor_brl"] = p["valor"] * fator
        compra = 1 if p["moeda"] == "BRL" else p["cambio_compra"]
        p["custo_brl"] = None if p["custo"] is None or compra is None else p["custo"] * compra
    return posicoes


def soma(posicoes, chave):
    total = collections.defaultdict(float)
    for p in posicoes: total[chave(p)] += p["valor_brl"]
    return dict(sorted(total.items(), key=lambda x: -x[1]))


def ler_meta(texto):
    """'acoes_globais=50,ipca=50' em dicionario; precisa somar 100."""
    meta = {}
    for parte in filter(None, re.split(r"[,;\s]+", texto or "")):
        classe, _, pct = parte.partition("=")
        if classe not in CLASSES: raise Erro(f'classe "{classe}" desconhecida na meta. Use: {", ".join(CLASSES)}')
        meta[classe] = float(pct)
    if meta and abs(sum(meta.values()) - 100) > 0.01: raise Erro(f"a meta soma {sum(meta.values()):g}%, e precisa somar 100%")
    return meta


def por_classe_da_meta(classes, meta):
    """Junta acoes dos EUA e do exterior nas globais, se a meta nao as separa."""
    junto = collections.defaultdict(float)
    for c, v in classes.items(): junto["acoes_globais" if c in DE_FORA and c not in meta else c] += v
    for c in meta: junto[c] += 0
    return dict(junto)


def faixa(peso):
    """5 pontos, ou 25% do proprio peso em fatias pequenas."""
    return min(FAIXA, peso / 4) if peso else FAIXA


def distancias(classes, meta):
    atual = por_classe_da_meta(classes, meta); total = sum(atual.values())
    linhas = [{"classe": c, "valor": v, "atual": 100 * v / total if total else 0, "meta": meta.get(c, 0)} for c, v in atual.items()]
    for l in linhas:
        l["distancia"] = l["atual"] - l["meta"]
        l["fora_da_faixa"] = abs(l["distancia"]) >= faixa(l["meta"])
    return sorted(linhas, key=lambda l: (-l["meta"], -l["atual"]))


def dividir_aporte(aporte, classes, meta):
    """Divide o aporte sem vender nada: enche primeiro o que esta mais abaixo da meta, medido em faixas para nao esquecer a fatia pequena."""
    atual = por_classe_da_meta(classes, meta); total = sum(atual.values()) + aporte
    faltas = sorted(((meta[c] / 100 * total - atual[c], faixa(meta[c]), c) for c in meta if meta[c] > 0), key=lambda f: -f[0] / f[1])
    nivel = soma_faltas = soma_faixas = 0
    for n, (falta, largura, _) in enumerate(faltas):
        soma_faltas, soma_faixas = soma_faltas + falta, soma_faixas + largura
        novo = (soma_faltas - aporte) / soma_faixas
        if n and novo >= falta / largura: break
        nivel = novo
    return {c: round(falta - nivel * largura, 2) for falta, largura, c in faltas if falta - nivel * largura > 0.005}


def calendario(classes, meta, mensal, meses):
    """A divisao de cada um dos proximos aportes, com precos parados."""
    atual, lista = por_classe_da_meta(classes, meta), []
    for _ in range(meses):
        lista.append(dividir_aporte(mensal, atual, meta))
        for c, v in lista[-1].items(): atual[c] += v
    return lista


def meses_ate_a_faixa(classes, meta, mensal, limite=600):
    """Meses de aporte, com precos parados, ate nada ficar fora da faixa. None se nao chega."""
    atual = por_classe_da_meta(classes, meta)
    for mes in range(limite + 1):
        if not any(l["fora_da_faixa"] for l in distancias(atual, meta)): return mes
        if mensal <= 0: return None
        for c, v in dividir_aporte(mensal, atual, meta).items(): atual[c] += v
    return None


def no_vencimento(posicoes, cdi=None, ipca=None):
    """Maior valor que a soma alcanca antes de algum papel vencer, com os juros contratados. None se faltar dado."""
    def ao_ano(p):
        if p["taxa"] is None: return None
        if p["indexador"] in ("cdi", "selic"): return None if cdi is None else cdi * p["taxa"] / 100
        if p["indexador"] == "ipca": return None if ipca is None else ((1 + ipca / 100) * (1 + p["taxa"] / 100) - 1) * 100
        return p["taxa"] if p["indexador"] in ("pre", "prefixado") else None
    hoje, taxas = datetime.date.today(), [ao_ano(p) for p in posicoes]
    if None in taxas or not all(p["vencimento"] for p in posicoes): return None
    return max(sum(p["valor_brl"] * (1 + t / 100) ** (max(0, (dia - hoje).days) / 365) for p, t in zip(posicoes, taxas) if p["vencimento"] >= dia)
               for dia in {p["vencimento"] for p in posicoes})


def custo_anual(posicoes):
    """(total, parte da custodia do Tesouro) em reais por ano. So conta a taxa que foi informada."""
    selic = sum(p["valor_brl"] for p in posicoes if p["tipo"] == "tesouro_selic")
    custodia = (max(0, selic - ISENTO_CUSTODIA_SELIC) + sum(p["valor_brl"] for p in posicoes if p["tipo"] in TESOURO_COM_CUSTODIA)) * CUSTODIA_TESOURO / 100
    return custodia + sum(p["valor_brl"] * p["taxa_adm"] / 100 for p in posicoes if p["taxa_adm"] is not None), custodia


def preso(p):
    """Papel de banco ou empresa que so paga no vencimento. Com liquidez diaria, pode sair hoje."""
    return bool(p["vencimento"] and p["tipo"] in COBERTOS_FGC | CREDITO_PRIVADO and p.get("liquidez") != "diaria")


def dos_eua(posicoes):
    """O que os EUA podem taxar numa heranca."""
    return [p for p in posicoes if p["domicilio"] in ("US", "EUA") or (not p["domicilio"] and p["moeda"] == "USD" and p["tipo"] in ("acao", "conta"))]


def ordem_de_venda(posicoes, meta, cambio=None, historico=None):
    """Em cada classe que sobra, o que sai primeiro. A regra esta em brasil/carteiras-modelo.md:
    risco grave, repetido, menos ganho por real vendido, taxa maior e, no empate, quem mais perdeu da referencia."""
    longo = [p for p in posicoes if p["objetivo"] in LONGO_PRAZO and p["tipo"] != "fgts"]
    sobra = {l["classe"]: l["valor"] - l["meta"] / 100 * sum(p["valor_brl"] for p in longo) for l in distancias(soma(longo, lambda p: p["classe"]), meta)}
    eua = sum(p["valor_brl"] for p in dos_eua(posicoes)) > LIMITE_HERANCA_EUA * (cambio or {}).get("USD", float("inf"))
    bancos = collections.defaultdict(float)
    for p in posicoes:
        if p["tipo"] in COBERTOS_FGC: bancos[simples(p["emissor"] or p["onde"])] += p["valor_brl"]
    globais = [p for p in longo if p["classe"] == "acoes_globais"]
    fica = min(globais, key=lambda p: (p["taxa_adm"] is None, p["taxa_adm"] or 0, -p["valor_brl"]))["ativo"] if globais else None
    linhas = []
    for nome in dict.fromkeys(p["ativo"] for p in longo):
        ps = [p for p in longo if p["ativo"] == nome]; p, valor = ps[0], sum(x["valor_brl"] for x in ps)
        classe = "acoes_globais" if p["classe"] in DE_FORA and p["classe"] not in meta else p["classe"]
        custo = valor if p["tipo"] == "conta" else None if any(x["custo_brl"] is None for x in ps) else sum(x["custo_brl"] for x in ps)
        ganho = None if custo is None else valor - custo
        graves = [n for n, sim in (("heranca", eua and p in dos_eua([p])), ("fgc", bancos[simples(p["emissor"] or p["onde"])] > LIMITE_FGC and p["tipo"] in COBERTOS_FGC), ("armadilha", p["tipo"] in ARMADILHAS)) if sim]
        medida = ((historico or {}).get(nome) or {}).get("periodos", {}); periodo = next((medida[k] for k in ("compra", "5", "3", "1") if k in medida), None)
        ref = next((x for x in (periodo or {"refs": []})["refs"] if x["nome"] != "CDI" or classe == "selic"), None)  # o CDI so julga quem e de CDI
        contra = None if not ref else ((1 + periodo["total"] / 100) / (1 + ref["total"] / 100)) ** (1 / max(1, periodo["anos"])) - 1
        linhas.append({"ativo": nome, "classe": classe, "valor": valor, "ganho": ganho, "ganho_pct": pct_de(ganho, valor), "taxa_adm": p["taxa_adm"], "graves": graves,
                       "repete": fica if fica and nome != fica and p["classe"] in DE_FORA else None, "preso": preso(p),
                       "contra_ref": None if contra is None else 100 * contra, "sobra": sobra[classe]})
    # Diferenca de ganho menor que 10 pontos, ou de taxa menor que 0,05, e empate.
    chave = lambda l: (l["classe"], l["preso"], not l["graves"], not l["repete"], 99 if l["ganho_pct"] is None else max(0, l["ganho_pct"] // 10), -round((l["taxa_adm"] or 0) / .05), l["contra_ref"] if l["contra_ref"] is not None else 0)
    linhas.sort(key=chave); n = collections.Counter()
    for l in linhas:
        l["ordem"] = None
        if l["sobra"] > 1 and not l["preso"]: n[l["classe"]] += 1; l["ordem"] = n[l["classe"]]
    return linhas


def pct_de(parte, total):
    return None if parte is None else 100 * parte / total if total else 0


def resumo(posicoes, meta=None, cambio=None, cdi=None, ipca=None):
    meta, cambio = meta or {}, cambio or {}
    objetivo = lambda p: p["objetivo"] or "longo prazo"
    longo = [p for p in posicoes if p["objetivo"] in LONGO_PRAZO and p["tipo"] != "fgts"]
    classes = soma(longo, lambda p: p["classe"])
    total, total_longo = sum(p["valor_brl"] for p in posicoes), sum(classes.values())
    pct = lambda v, t: 100 * v / t if t else 0

    fgc, papeis = collections.defaultdict(lambda: {"valor": 0.0, "ativos": [], "emissor_informado": True}), collections.defaultdict(list)
    for p in posicoes:
        if p["tipo"] in COBERTOS_FGC:
            g = fgc[simples(p["emissor"] or p["onde"])]; papeis[simples(p["emissor"] or p["onde"])].append(p)
            g["nome"] = p["emissor"] or p["onde"]; g["valor"] += p["valor_brl"]; g["ativos"].append(p["ativo"])
            g["emissor_informado"] &= bool(p["emissor"])
    for chave, g in fgc.items(): g["no_vencimento"] = no_vencimento(papeis[chave], cdi, ipca)
    com_taxa = [p for p in posicoes if p["taxa_adm"] is not None]
    custo, custodia = custo_anual(posicoes)
    eua = dos_eua(posicoes)
    eua_brl = sum(p["valor_brl"] for p in eua)
    acoes = sum(v for c, v in classes.items() if c in ACOES)
    ganhos = [{"ativo": p["ativo"], "tipo": p["tipo"], "valor": p["valor_brl"], "ganho": p["valor_brl"] - p["custo_brl"],
               "desde": str(p["data_compra"] or "")} for p in posicoes if p["custo_brl"] is not None]
    r = {
        "total": total, "longo_prazo": total_longo,
        "por_objetivo": soma([p for p in posicoes if p["tipo"] != "fgts"], lambda p: "longo prazo" if p["objetivo"] in LONGO_PRAZO else objetivo(p)),
        "fgts": sum(p["valor_brl"] for p in posicoes if p["tipo"] == "fgts"),
        "classes": {c: {"valor": v, "pct": pct(v, total_longo)} for c, v in classes.items()},
        "acoes_pct": pct(acoes, total_longo), "brasil_nas_acoes_pct": pct(classes.get("acoes_brasil", 0), acoes),
        "por_moeda": soma(posicoes, lambda p: p["moeda"]), "por_instituicao": soma(posicoes, lambda p: p["onde"] or "?"),
        "maiores": [{"ativo": a, "valor": v, "pct": pct(v, total_longo)} for a, v in list(soma(longo, lambda p: p["ativo"]).items())[:10]],
        "ativos_longo_prazo": len({p["ativo"] for p in longo}),
        "acoes_avulsas_pct": pct(sum(p["valor_brl"] for p in longo if p["tipo"] == "acao"), total_longo),
        "satelites_pct": pct(sum(classes.get(c, 0) for c in ("fii", "ouro", "cripto")), total_longo),
        "custo_anual": custo, "custodia_tesouro": custodia,
        "mais_caros": sorted(({"ativo": p["ativo"], "taxa_adm": p["taxa_adm"], "por_ano": p["valor_brl"] * p["taxa_adm"] / 100} for p in com_taxa), key=lambda x: -x["por_ano"])[:5],
        "sem_taxa_informada": [p["ativo"] for p in posicoes if p["tipo"] in COM_TAXA and p["taxa_adm"] is None],
        "fgc": sorted(({**g, "acima_do_limite": max(0, g["valor"] - LIMITE_FGC)} for g in fgc.values()), key=lambda g: -g["valor"]),
        "credito_privado": soma([p for p in posicoes if p["tipo"] in CREDITO_PRIVADO], lambda p: p["emissor"] or p["ativo"]),
        "domicilio_eua": {"valor_brl": eua_brl, "valor_usd": eua_brl / cambio["USD"] if cambio.get("USD") else None, "ativos": [p["ativo"] for p in eua]},
        "ganhos": sorted(ganhos, key=lambda g: g["ganho"]),
        "vencimentos": sorted(({"ativo": p["ativo"], "vencimento": str(p["vencimento"]), "valor": p["valor_brl"]} for p in posicoes if p["vencimento"]), key=lambda v: v["vencimento"]),
        "falta_classificar": [p["ativo"] for p in posicoes if p["classe"] == "?"],
        "falta_cambio_compra": [p["ativo"] for p in posicoes if p["custo"] is not None and p["custo_brl"] is None],
        "falta_domicilio": [p["ativo"] for p in posicoes if not p["domicilio"] and p["moeda"] != "BRL"],
    }
    if meta: r["meta"] = distancias(classes, meta)
    return r


def troca(valor, custo, aliquota, taxa_atual, taxa_nova, retorno=10.0, aliquota_final=None, anos=40):
    """Vender hoje pagando o imposto, ou deixar? Compara o valor liquido, depois do imposto, em cada ano."""
    final = aliquota if aliquota_final is None else aliquota_final
    imposto = max(0, valor - custo) * aliquota / 100
    def liquido(inicio, base, taxa, n):
        fim = inicio * (1 + (retorno - taxa) / 100) ** n
        return fim - max(0, fim - base) * final / 100
    vantagem = {n: liquido(valor - imposto, valor - imposto, taxa_nova, n) - liquido(valor, custo, taxa_atual, n) for n in range(1, anos + 1)}
    return {"imposto_hoje": imposto, "prejuizo_a_compensar": max(0, custo - valor), "recebe": valor - imposto,
            "economia_no_primeiro_ano": (valor - imposto) * (taxa_atual - taxa_nova) / 100,
            "anos_ate_compensar": next((n for n, v in vantagem.items() if v >= 0), None),
            "vantagem_em": {n: vantagem[n] for n in (5, 10, 20) if n <= anos}, "retorno_suposto": retorno}


def queda(patrimonio, acoes, queda_acoes=QUEDA_ACOES, queda_ipca=QUEDA_IPCA):
    """Perda em reais para cada % em acoes: so as acoes caindo, e junto com o resto em IPCA+ longo."""
    linhas = []
    for a in acoes:
        so, junto = a * queda_acoes / 100, a * queda_acoes / 100 + (100 - a) * queda_ipca / 100
        linhas.append({"acoes": a, "so_acoes_pct": so, "so_acoes": patrimonio * so / 100, "com_ipca_pct": junto, "com_ipca": patrimonio * junto / 100})
    return linhas


def meta_financeira(gasto, outras_rendas, retirada, patrimonio, aporte, anos, retornos=(2.0, 4.0, 6.0), anos_sem_renda=0):
    """Tudo em reais de hoje; gasto, rendas e aporte por mes. Os retornos sao hipoteses, acima da inflacao e ja sem custos.
    anos_sem_renda: tempo entre parar de trabalhar e comecar o INSS. A carteira paga essa parte, contada sem rendimento."""
    ponte = min(gasto, outras_rendas) * 12 * anos_sem_renda
    necessario = max(0, gasto - outras_rendas) * 12 / (retirada / 100) + ponte
    cenarios = []
    for r in retornos:
        i, n = (1 + r / 100) ** (1 / 12) - 1, round(anos * 12)
        fator = ((1 + i) ** n - 1) / i if i else n
        final = patrimonio * (1 + i) ** n + aporte * fator
        saldo, mes = patrimonio, 0
        while saldo < necessario and mes < 960: saldo, mes = saldo * (1 + i) + aporte, mes + 1
        cenarios.append({"retorno_real": r, "patrimonio_final": final, "cobre_pct": 100 * final / necessario if necessario else None,
                         "aporte_necessario": max(0, (necessario - patrimonio * (1 + i) ** n) / fator) if n else None,
                         "anos_ate_a_meta": mes / 12 if saldo >= necessario else None})
    return {"necessario": necessario, "ponte": ponte, "anos": anos, "cenarios": cenarios}


def projetar(total, retorno, anos, aporte=0, fluxos=(), recebe=(), custo_extra=0, parado=0, adiado=0, ipca=IPCA_SUPOSTO):
    """Patrimonio em reais de hoje, mes a mes. O mesmo retorno para tudo: supor que uma classe rende mais seria previsao.
    fluxos: (mes inicial, mes final ou None, reais por mes); recebe: (mes, reais). custo_extra: taxas por ano acima das do plano.
    parado e adiado (imposto que ficou para depois) nao rendem, e a inflacao os encolhe."""
    i, saldo = (1 + retorno / 100) ** (1 / 12) - 1, total
    for mes in range(1, round(anos * 12) + 1):
        saldo = saldo * (1 + i) + aporte + sum(v for de, ate, v in fluxos if de <= mes and (ate is None or mes <= ate)) + sum(v for m, v in recebe if m == mes)
        if mes % 12 == 0: saldo -= custo_extra * (1 + retorno / 100) ** (mes // 12)
    return saldo + (parado - adiado) / (1 + ipca / 100) ** anos


# ---- Saida ----

def regras_do_ir():
    """Tabela anual e deducoes, lidas de brasil/regras-2027.md: imposto nao fica escrito no codigo."""
    t = REGRAS.read_text(encoding="utf-8"); trecho = t[t.index("**Tabela anual**"):t.index("**Imposto mínimo")]
    v = lambda x: float(x.replace(".", "").replace(",", "."))
    linha = lambda nome: v(re.search(rf"^\| {nome} \|.*?R\$ ([\d.]+,\d\d)", trecho, re.M)[1])
    faixas = [(v(teto or "0") or float("inf"), v(aliq or "0"), v(ded or "0")) for teto, aliq, ded in
              re.findall(r"^\| (?:Até R\$ ([\d.,]+)|Acima) \| ([\d,]+)%? \| (?:R\$ )?([\d.,]+) \|", trecho, re.M)]
    zera, some, a, b = map(v, re.search(r"zera até R\$ ([\d.]+);.*? a R\$ ([\d.]+), abate-se `([\d.,]+) − ([\d,]+)", trecho).groups())
    if len(faixas) != 5: raise Erro("nao consegui ler a tabela anual em brasil/regras-2027.md")
    return {"faixas": faixas, "simplificado_ate": linha("Desconto simplificado"), "dependente": linha("Dependente"), "educacao": linha("Educação"), "reducao": (zera, some, a, b), "simplificado_pct": 20, "pgbl_pct": 12}


def imposto(renda, inss=0, dependentes=0, educacao=(), saude=0, outras=0, pgbl=0, regras=None):
    """Compara os modelos da declaracao, com e sem PGBL. A economia do PGBL e contra o melhor modelo sem ele."""
    r = regras or regras_do_ir()
    def devido(base):
        teto, aliq, ded = next(f for f in r["faixas"] if base <= f[0]); bruto = max(0, base * aliq / 100 - ded)
        zera, some, a, b = r["reducao"]
        return 0.0 if renda <= zera else max(0, bruto - (a - b * renda if renda <= some else 0))
    limite = renda * r["pgbl_pct"] / 100
    deducoes = inss + dependentes * r["dependente"] + sum(min(x, r["educacao"]) for x in educacao) + saude + outras
    completo = lambda p: devido(max(0, renda - deducoes - min(p, limite)))
    simplificado = devido(renda - min(renda * r["simplificado_pct"] / 100, r["simplificado_ate"]))
    sem, feito, cheio = completo(0), completo(pgbl), completo(limite)
    melhor = lambda x: min(simplificado, x)
    return {"limite_pgbl": limite, "pgbl_feito": pgbl, "falta": max(0, limite - pgbl), "passou": max(0, pgbl - limite), "deducoes": deducoes, "simplificado": simplificado, "completo_sem_pgbl": sem,
            "completo": feito, "completo_com_limite": cheio, "modelo_sem_pgbl": "completo" if sem < simplificado else "simplificado", "modelo_hoje": "completo" if feito < simplificado else "simplificado",
            "modelo_com_limite": "completo" if cheio < simplificado else "simplificado", "economia_do_feito": melhor(sem) - melhor(feito), "economia_do_que_falta": melhor(feito) - melhor(cheio), "sem_previdencia_oficial": not inss}


def reais(v):
    return "–" if v is None else ("-" if v < -0.5 else "") + "R$ " + f"{abs(v):,.0f}".replace(",", ".")


def pct(v, casas=1):
    return "–" if v is None else f"{round(v, casas) + 0.0:.{casas}f}%".replace(".", ",")


def tabela(titulo, cabecalho, linhas):
    if not linhas: return
    print(f"\n### {titulo}\n\n| {' | '.join(cabecalho)} |\n|{'---|' * len(cabecalho)}")
    for l in linhas: print("| " + " | ".join(map(str, l)) + " |")


def mostra_resumo(r):
    sem_classe = r["classes"].get("?")
    if sem_classe: print(f"ATENCAO: {pct(sem_classe['pct'])} do longo prazo esta sem classe. As porcentagens de acoes so valem depois de preencher: {', '.join(r['falta_classificar'])}\n")
    print(f"Total: {reais(r['total'])} | longo prazo: {reais(r['longo_prazo'])}" + ("" if sem_classe else f" | acoes: {pct(r['acoes_pct'])} do longo prazo"
          f" | Brasil nas acoes: {pct(r['brasil_nas_acoes_pct'])}") + (f" | FGTS: {reais(r['fgts'])}" if r["fgts"] else ""))
    tabela("Por objetivo", ("Objetivo", "Valor"), [(o, reais(v)) for o, v in r["por_objetivo"].items()])
    tabela("Classes (so longo prazo)", ("Classe", "Valor", "Peso"), [(c, reais(x["valor"]), pct(x["pct"])) for c, x in r["classes"].items()])
    if "meta" in r:
        falta = lambda l: l["valor"] - l["meta"] / 100 * r["longo_prazo"]
        tabela("Diagnostico: a meta e o que a pessoa tem", ("Classe", "Meta", "Hoje", "Diferenca", "Em reais", "Fora da faixa"),
               [(l["classe"], f"{pct(l['meta'], 0)}, {reais(l['meta'] / 100 * r['longo_prazo'])}", f"{pct(l['atual'])}, {reais(l['valor'])}", f"{l['distancia']:+.1f}".replace(".", ","),
                 f"{'sobram' if falta(l) > 0 else 'faltam'} {reais(abs(falta(l)))}", "sim" if l["fora_da_faixa"] else "") for l in r["meta"]])
        print(f"\nTotal em acoes: {pct(r['acoes_pct'])} hoje, {pct(sum(l['meta'] for l in r['meta'] if l['classe'] in ACOES), 0)} na meta")
    if r.get("ordem"):
        nomes = {"heranca": "risco de heranca nos EUA", "fgc": "acima do FGC", "armadilha": "produto-armadilha"}
        tabela("O que vender primeiro, em cada classe que sobra", ("Classe", "Ordem", "Ativo", "Valor", "Ganho embutido", "Taxa", "Contra a referencia, ao ano", "Motivo"),
               [(l["classe"], l["ordem"] or "preso ate vencer", l["ativo"], reais(l["valor"]), pct(l["ganho_pct"], 0), pct(l["taxa_adm"], 2), "–" if l["contra_ref"] is None else f"{l['contra_ref']:+.1f}".replace(".", ","),
                 "; ".join([nomes[g] for g in l["graves"]] + ([f"repete {l['repete']}"] if l["repete"] else []))) for l in r["ordem"] if l["sobra"] > 1])
    tabela(f"Maiores posicoes ({r['ativos_longo_prazo']} ativos no longo prazo)", ("Ativo", "Valor", "Peso"), [(m["ativo"], reais(m["valor"]), pct(m["pct"])) for m in r["maiores"]])
    print(f"\nAcoes avulsas: {pct(r['acoes_avulsas_pct'])} | FII, ouro e cripto: {pct(r['satelites_pct'])} do longo prazo")
    tabela(f"Custo: {reais(r['custo_anual'])} por ano", ("Mais caros", "Taxa", "Por ano"), [(m["ativo"], pct(m["taxa_adm"], 2), reais(m["por_ano"])) for m in r["mais_caros"]] + ([("Custodia do Tesouro (secundaria)", pct(CUSTODIA_TESOURO, 2), reais(r["custodia_tesouro"]))] if r["custodia_tesouro"] else []))
    tabela("FGC por emissor", ("Emissor", "Valor", "Acima do limite", "Pico com os juros, ate vencer"),
           [(g["nome"] + ("" if g["emissor_informado"] else " (emissor nao informado: usei a instituicao)"), reais(g["valor"]), reais(g["acima_do_limite"]) if g["acima_do_limite"] else "", reais(g["no_vencimento"]) + (" (passa)" if (g["no_vencimento"] or 0) > LIMITE_FGC else "")) for g in r["fgc"]])
    tabela("Credito privado, sem FGC", ("Devedor", "Valor"), [(e, reais(v)) for e, v in r["credito_privado"].items()])
    e = r["domicilio_eua"]
    if e["ativos"]:
        usd = "" if e["valor_usd"] is None else f" ({reais(e['valor_usd']).replace('R$', 'US$')}, limite de {reais(LIMITE_HERANCA_EUA).replace('R$', 'US$')})"
        print(f"\nAtivos dos EUA, para o imposto de heranca: {reais(e['valor_brl'])}{usd}: {', '.join(e['ativos'])}"
              + (f". INCOMPLETO, falta o domicilio de: {', '.join(r['falta_domicilio'])}" if r["falta_domicilio"] else ""))
    tabela("Ganho ou perda", ("Ativo", "Valor", "Ganho", "Desde"), [(g["ativo"], reais(g["valor"]), reais(g["ganho"]), g["desde"]) for g in r["ganhos"]])
    tabela("Vencimentos", ("Data", "Ativo", "Valor"), [(v["vencimento"], v["ativo"], reais(v["valor"])) for v in r["vencimentos"]])
    tabela("Por instituicao", ("Onde", "Valor"), [(o, reais(v)) for o, v in r["por_instituicao"].items()])
    for chave, texto in (("sem_taxa_informada", "Falta a taxa_adm"), ("falta_domicilio", "Falta o domicilio"),
                         ("falta_cambio_compra", "Falta o cambio_compra: sem ele nao da para saber o ganho em reais")):
        if r[chave]: print(f"\n{texto}: {', '.join(r[chave])}")


def cambios(texto):
    pares = [x.partition("=") for x in filter(None, (texto or "").split(","))]
    try: return {m.strip().upper(): float(v) for m, _, v in pares}
    except ValueError: raise Erro("cambio se escreve assim: --cambio USD=5.40,EUR=6.10") from None


def principal(argv=None):
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = a.add_subparsers(dest="comando", required=True)
    for nome in ("resumo", "aporte"):
        c = s.add_parser(nome); c.add_argument("arquivo")
        c.add_argument("--cambio", help="USD=5.40,EUR=6.10"); c.add_argument("--meta", help="acoes_globais=50,ipca=50", required=nome == "aporte")
        c.add_argument("--milhar", choices=".,", help="separador de milhar, se o arquivo for ambiguo")
        if nome == "aporte": c.add_argument("--valor", type=float, required=True, help="aporte mensal"); c.add_argument("--meses", type=int, default=1, help="mostra a divisao dos proximos N aportes")
        else: c.add_argument("--historico", help="arquivo de historico.py, para desempatar a ordem de venda"); c.add_argument("--gasto", type=float, help="gasto por mes, para contar os meses de reserva"); c.add_argument("--cdi", type=float, help="% ao ano, para o FGC no vencimento"); c.add_argument("--ipca", type=float, help="% ao ano, hipotese")
    c = s.add_parser("queda"); c.add_argument("--patrimonio", type=float, required=True, help="so o de longo prazo"); c.add_argument("--acoes", required=True, help="porcentagens: 40,55,60")
    c = s.add_parser("troca")
    for n in ("valor", "custo", "aliquota", "taxa-atual", "taxa-nova"): c.add_argument(f"--{n}", type=float, required=True)
    c.add_argument("--retorno", type=float, default=10.0, help="nominal ao ano, hipotese"); c.add_argument("--aliquota-final", type=float)
    c = s.add_parser("meta")
    for n in ("gasto", "retirada", "patrimonio", "aporte", "anos"): c.add_argument(f"--{n}", type=float, required=True)
    c.add_argument("--outras-rendas", type=float, default=0); c.add_argument("--anos-sem-renda", type=float, default=0, help="entre parar de trabalhar e comecar o INSS"); c.add_argument("--retornos", default="2,4,6")
    c = s.add_parser("imposto"); c.add_argument("--renda", type=float, required=True, help="tributavel no ano, bruta, sem 13o nem PLR")
    for n, ajuda in (("inss", "INSS ou regime proprio pago no ano"), ("saude", "medico, dentista, plano"), ("outras", "pensao judicial, por exemplo"), ("pgbl", "ja aplicado em PGBL no ano, sem VGBL")): c.add_argument(f"--{n}", type=float, default=0, help=ajuda)
    c.add_argument("--dependentes", type=int, default=0); c.add_argument("--educacao", default="", help="um valor por pessoa: 8000,3000")
    for c in s.choices.values(): c.add_argument("--json", action="store_true")
    o = a.parse_args(argv)
    if o.comando in ("resumo", "aporte"):
        posicoes, erros, avisos = ler(o.arquivo, o.milhar)
        for x in avisos: print("AVISO", x, file=sys.stderr)
        if erros: raise Erro("corrija o arquivo antes:\n  " + "\n  ".join(erros))
        cambio, alvo = cambios(o.cambio), ler_meta(o.meta)
        r = resumo(em_reais(posicoes, cambio), alvo, cambio, getattr(o, "cdi", None), getattr(o, "ipca", None))
        if alvo and r["falta_classificar"]: raise Erro(f"preencha a classe antes de comparar com a meta: {', '.join(r['falta_classificar'])}")
        if o.comando == "resumo" and alvo:
            r["ordem"] = ordem_de_venda(posicoes, alvo, cambio, json.loads(Path(o.historico).read_text(encoding="utf-8"))["ativos"] if o.historico else None)
        if o.comando == "aporte":
            classes = {c: x["valor"] for c, x in r["classes"].items()}
            r = {"divisoes": calendario(classes, alvo, o.valor, max(1, o.meses)), "meses_ate_a_faixa": meses_ate_a_faixa(classes, alvo, o.valor)}
    elif o.comando == "troca": r = troca(o.valor, o.custo, o.aliquota, o.taxa_atual, o.taxa_nova, o.retorno, o.aliquota_final)
    elif o.comando == "queda": r = queda(o.patrimonio, [float(x) for x in o.acoes.split(",")])
    elif o.comando == "imposto": r = imposto(o.renda, o.inss, o.dependentes, [float(x) for x in o.educacao.split(",") if x], o.saude, o.outras, o.pgbl)
    else: r = meta_financeira(o.gasto, o.outras_rendas, o.retirada, o.patrimonio, o.aporte, o.anos, tuple(map(float, o.retornos.split(","))), o.anos_sem_renda)

    if o.json: print(json.dumps(r, ensure_ascii=False, indent=1))
    elif o.comando == "resumo":
        mostra_resumo(r)
        if o.gasto: print(f"\nReserva: {r['por_objetivo'].get('reserva', 0) / o.gasto:.1f} meses de gasto".replace(".", ","))
    elif o.comando == "queda":
        tabela("Perda no longo prazo (hipoteses)", ("Em acoes", f"Acoes caem {QUEDA_ACOES}%", "Sobra", f"E o resto, em IPCA+ longo, cai {QUEDA_IPCA}% junto", "Sobra"),
               [(pct(l["acoes"], 0), f"-{pct(l['so_acoes_pct'])}, {reais(l['so_acoes'])}", reais(o.patrimonio - l["so_acoes"]), f"-{pct(l['com_ipca_pct'])}, {reais(l['com_ipca'])}", reais(o.patrimonio - l["com_ipca"])) for l in r])
    elif o.comando == "aporte":
        usadas = [c for c in alvo if any(c in d for d in r["divisoes"])]
        tabela("Proximos aportes (precos parados)", ("Mes", *usadas), [(n, *(reais(d.get(c, 0)) for c in usadas)) for n, d in enumerate(r["divisoes"], 1)])
        m = r["meses_ate_a_faixa"]
        print("\nSo com aportes, a carteira nao volta para a faixa da meta. Veja tambem os vencimentos, no resumo." if m is None else "\nJa esta na faixa da meta." if m == 0 else f"\nSo com aportes, volta para a faixa da meta em {m} meses (precos parados).")
    elif o.comando == "imposto":
        tabela("Imposto do ano (regras da declaracao de 2027)", ("Modelo", "Imposto"), [("Simplificado", reais(r["simplificado"])), ("Completo, sem PGBL", reais(r["completo_sem_pgbl"]))]
               + ([(f"Completo, com os {reais(r['pgbl_feito'])} de PGBL ja feitos", reais(r["completo"]))] if r["pgbl_feito"] else []) + [(f"Completo, com PGBL no limite de {reais(r['limite_pgbl'])}", reais(r["completo_com_limite"]))])
        print(f"\nHoje o melhor modelo e o {r['modelo_hoje']}.", f"O PGBL ja feito poupa {reais(r['economia_do_feito'])}." if r["pgbl_feito"] else "")
        if r["passou"]: print(f"PASSOU do limite em {reais(r['passou'])}: essa parte nao abate, e ainda paga imposto na saida.")
        if r["sem_previdencia_oficial"]: print("SEM INSS ou regime proprio informado: a lei so deixa abater PGBL de quem contribui.")
        elif r["falta"] < 1: print("O limite de 12% ja foi usado.")
        elif r["economia_do_que_falta"] < 1: print("Mais PGBL NAO reduz o imposto deste ano: o simplificado continua melhor, ou ja nao ha imposto.")
        else: print(f"Aplicar os {reais(r['falta'])} que faltam poupa {reais(r['economia_do_que_falta'])}: {pct(100 * r['economia_do_que_falta'] / r['falta'])} do valor, no modelo {r['modelo_com_limite']}. O prazo e o ultimo dia de expediente bancario do ano, e a seguradora fecha antes.")
    elif o.comando == "troca":
        n = r["anos_ate_compensar"]
        print(f"Imposto hoje: {reais(r['imposto_hoje'])} | sobra: {reais(r['recebe'])} | economia no primeiro ano: {reais(r['economia_no_primeiro_ano'])}")
        if r["prejuizo_a_compensar"]: print(f"Prejuizo que pode compensar ganhos: {reais(r['prejuizo_a_compensar'])}")
        print("Nao compensa em 40 anos." if n is None else f"A troca se paga em {n} ano(s).", f"Hipotese: {pct(r['retorno_suposto'])} ao ano antes das taxas.")
        print("Vantagem de trocar:", ", ".join(f"{reais(v)} em {k} anos" for k, v in r["vantagem_em"].items()))
    else:
        print(f"Patrimonio necessario: {reais(r['necessario'])}, em reais de hoje, antes do imposto dos resgates")
        if r["ponte"]: print(f"Inclui {reais(r['ponte'])} para pagar o que as outras rendas so cobrem depois de {o.anos_sem_renda:g} anos")
        tabela(f"Em {o.anos:g} anos (hipoteses de retorno acima da inflacao, nao previsao)", ("Retorno real", "Patrimonio", "Cobre", "Aporte mensal que chega la", "Anos ate juntar esse valor"),
               [(pct(c["retorno_real"]), reais(c["patrimonio_final"]), pct(c["cobre_pct"], 0), reais(c["aporte_necessario"]), "–" if c["anos_ate_a_meta"] is None else f"{c['anos_ate_a_meta']:.1f}".replace(".", ",")) for c in r["cenarios"]])


if __name__ == "__main__":
    try: principal()
    except (Erro, FileNotFoundError) as e: sys.exit(f"ERRO: {e}")
