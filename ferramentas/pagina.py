#!/usr/bin/env python3
"""Transforma a analise (JSON) numa pagina que abre no navegador, sem internet. So usa a biblioteca padrao.

  python3 ferramentas/pagina.py perfil/maria/analises/2026-12-29.json --abrir

O formato do JSON esta em .claude/skills/analisar-carteira/relatorio.md, com um exemplo em exemplos/bruno/analise.json.
A carteira "depois" nunca e escrita a mao: sai das vendas e compras de cada mudanca. A pagina deixa ligar e desligar
cada uma, e aqui se calculam todas as combinacoes, para que so exista uma conta de compra e venda.
"""
import argparse, collections, datetime, hashlib, itertools, json, math, re, sys, webbrowser
from pathlib import Path

import carteira as c

R = Path(__file__).resolve().parent.parent
MODELO = Path(__file__).resolve().parent / "pagina.html"
MAX_MUDANCAS, MAX_VEREDITO = 6, 140
TEXTOS_MUDANCA = ("titulo", "problema", "porque", "teoria", "custo", "evita", "quando", "mudaria_de_ideia")
DECISOES = ("adoto", "duvida", "nao")
PREVIDENCIA = ("pgbl", "vgbl", "previdencia_empresa")
VERBOS = {"conta": "Usar", "fgts": "Sacar", **dict.fromkeys(PREVIDENCIA, "Resgatar")}
PRESOS = c.COBERTOS_FGC | c.CREDITO_PRIVADO
SAIDA = "saida"  # objetivo do dinheiro que deixa a carteira: divida quitada, imposto pago
PARADO = {"esperando investir", "parado"}  # na conta, sem render: entra na projecao encolhendo com a inflacao


def principios():
    """Os dez principios, lidos da tabela da base."""
    texto = (R / "brasil/filosofia-no-brasil.md").read_text(encoding="utf-8")
    return {int(n): nome.strip() for n, nome in re.findall(r"^\| (\d+)\. ([^|]+)\|", texto, re.M)}


def artigo(caminho):
    """Titulo e endereco de um artigo da base. Os de brasil/ nao tem copia na internet."""
    cab = (R / caminho).read_text(encoding="utf-8").partition("\n---\n")[0]
    acha = lambda nome: (re.search(rf'^{nome}:\s*"?(.*?)"?\s*$', cab, re.M) or ["", ""])[1]
    return {"titulo": acha("titulo") or Path(caminho).stem, "url": acha("fonte") if caminho.startswith("wiki/") else ""}


def quando(texto):
    """'2028', '2028-04' ou '2028-04-30' em data. So o ano: janeiro."""
    try: return datetime.date.fromisoformat({4: f"{texto}-01-01", 7: f"{texto}-01"}.get(len(str(texto)), str(texto)))
    except ValueError: raise c.Erro(f'"{texto}" nao e uma data (use AAAA, AAAA-MM ou AAAA-MM-DD)') from None


def longo_prazo(itens):
    return c.soma([i for i in itens if i["objetivo"] in c.LONGO_PRAZO], lambda i: i["classe"])


def aplicar(itens, mudancas):
    """Faz as vendas e compras, na ordem. Devolve (itens depois, erros)."""
    itens, erros = [dict(i) for i in itens], []
    for n, m in enumerate(mudancas, 1):
        saiu = 0
        for s in m.get("sai", []):
            tem = [i for i in itens if i["ativo"] == s.get("ativo") and i["valor_brl"] > 0]
            saldo = sum(i["valor_brl"] for i in tem)
            if not tem: erros.append(f"mudanca {n}: \"{s.get('ativo')}\" nao esta na carteira, ou ja foi todo vendido"); continue
            v = saldo if s.get("valor") == "tudo" else s.get("valor")
            if not isinstance(v, (int, float)) or v <= 0: erros.append(f"mudanca {n}: valor de saida de {s['ativo']} precisa ser um numero ou \"tudo\""); continue
            if v > saldo + 1: erros.append(f"mudanca {n}: sai {c.reais(v)} de {s['ativo']}, mas so ha {c.reais(saldo)}"); continue
            s["valor"] = v = min(v, saldo); saiu += v
            for i in tem: tira = min(v, i["valor_brl"]); i["valor_brl"] -= tira; v -= tira
        entrou = 0
        for e in m.get("entra", []):
            igual = next((i for i in itens if i["ativo"] == e.get("ativo")), None)
            objetivo = c.simples(e.get("objetivo") or "aposentadoria")
            classe = e.get("classe") or (igual or {}).get("classe") or ("outro" if objetivo == SAIDA else None)
            if not e.get("ativo") or not isinstance(e.get("valor"), (int, float)) or e["valor"] <= 0: erros.append(f"mudanca {n}: cada entrada precisa de ativo e valor maior que zero"); continue
            if classe not in c.CLASSES: erros.append(f"mudanca {n}: diga a classe de {e['ativo']}. Use: {', '.join(c.CLASSES)}"); continue
            e["objetivo"] = objetivo; entrou += e["valor"]
            if objetivo != SAIDA: itens.append({"ativo": e["ativo"], "classe": classe, "objetivo": objetivo, "valor_brl": e["valor"], "moeda": "BRL", "domicilio": str(e.get("domicilio") or (igual or {}).get("domicilio") or "").upper(),
                                                "taxa_adm": e.get("taxa_adm", (igual or {}).get("taxa_adm")), "tipo": (igual or {}).get("tipo", ""), "vencimento": (igual or {}).get("vencimento")})
        if (m.get("sai") or m.get("entra")) and abs(saiu - entrou) > max(1, saiu / 200):
            erros.append(f"mudanca {n}: sai {c.reais(saiu)} e entra {c.reais(entrou)}. Os dois lados precisam bater; imposto e divida quitada entram com objetivo \"{SAIDA}\"")
    return [i for i in itens if i["valor_brl"] > 0.5], erros


def fundamento(x, onde, nomes, com_artigo=True):
    """Todo conselho aponta um principio da base, e o artigo de onde saiu."""
    e = [] if x.get("principio") in nomes else [f"{onde}: principio precisa ser um numero de 1 a {len(nomes)}, da tabela de brasil/filosofia-no-brasil.md"]
    if com_artigo and (not re.fullmatch(r"(wiki|brasil)(/[\w-]+)+\.md", str(x.get("artigo"))) or not (R / x["artigo"]).is_file()): e.append(f"{onde}: artigo \"{x.get('artigo')}\" nao existe em wiki/ ou brasil/")
    return e


def efeitos(x, onde):
    """Erros no que a mudanca faz com o dinheiro do mes: {"aporte": [{por_mes, de, ate}], "recebe": [{quando, valor, texto}]}."""
    e, numero = [], lambda v: isinstance(v, (int, float))
    for a in (x or {}).get("aporte", []): e += [] if numero(a.get("por_mes")) and a.get("de") else [f"{onde}: cada aporte precisa de por_mes (numero) e de (AAAA-MM)"]
    for a in (x or {}).get("recebe", []): e += [] if numero(a.get("valor")) and a.get("quando") and a.get("texto") else [f"{onde}: cada recebe precisa de quando (AAAA-MM), valor (numero) e texto"]
    for q in [a.get(k) for a in (x or {}).get("aporte", []) for k in ("de", "ate")] + [a.get("quando") for a in (x or {}).get("recebe", [])]:
        try: q and quando(q)
        except c.Erro as erro: e.append(f"{onde}: {erro}")
    return e


def conferir(d, nomes):
    """Erros de preenchimento do JSON, antes de qualquer conta."""
    e = [f"falta \"{k}\"" for k in ("data", "carteira", "veredito", "resumo", "pessoa", "meta", "porque_meta", "comprar", "mudancas", "plano", "rodape") if k not in d]
    if e: return e
    if len(d["veredito"]) > MAX_VEREDITO: e.append(f"o veredito e o titulo da pagina: ate {MAX_VEREDITO} letras. O resto vai em \"resumo\"")
    if len(d["mudancas"]) > MAX_MUDANCAS: e.append(f"no maximo {MAX_MUDANCAS} mudancas. As outras vao em \"depois\"")
    e += [f"pessoa: falta \"{k}\", em numero" for k in ("idade", "idade_parar", "gasto_depois", "retirada", "aporte") if not isinstance(d["pessoa"].get(k), (int, float))]
    if not e and not 0 < d["pessoa"]["idade_parar"] - d["pessoa"]["idade"] <= 60: e.append("pessoa: idade_parar precisa ser maior que idade. Quem ja parou: use a idade de hoje mais 1")
    if not e and d["pessoa"]["retirada"] <= 0: e.append("pessoa: retirada precisa ser maior que zero (% ao ano)")
    if d["pessoa"].get("outras_rendas") and not d["pessoa"].get("idade_outras_rendas"): e.append("pessoa: diga em que idade as outras_rendas comecam (idade_outras_rendas)")
    e += efeitos({"aporte": d["pessoa"].get("aporte_muda", [])}, "pessoa, aporte_muda")
    for i, x in enumerate(d["mudancas"] + d.get("de_acordo", []), 1):
        onde = f"mudanca {i}" if i <= len(d["mudancas"]) else f"de_acordo {i - len(d['mudancas'])}"
        e += [f"{onde}: falta \"{k}\"" for k in (TEXTOS_MUDANCA if i <= len(d["mudancas"]) else ("ponto", "porque")) if not str(x.get(k) or "").strip()]
        e += fundamento(x, onde, nomes, i <= len(d["mudancas"]))
        if i > len(d["mudancas"]): continue
        e += efeitos(x.get("efeito"), f"{onde}, efeito") + efeitos((x.get("se_nao") or {}).get("efeito"), f"{onde}, se_nao")
        if x.get("se_nao") and not str(x["se_nao"].get("texto") or "").strip(): e.append(f"{onde}, se_nao: diga em \"texto\" o que acontece sem ela")
        if any(s.get("valor") == "tudo" for s in (x.get("se_nao") or {}).get("sai", [])): e.append(f"{onde}, se_nao: escreva o valor em reais, e nao \"tudo\"")
        if x.get("decisao") and x["decisao"] not in DECISOES: e.append(f"{onde}: decisao precisa ser {', '.join(DECISOES)}")
        try: x.get("prazo") and quando(x["prazo"])
        except c.Erro as erro: e.append(f"{onde}, prazo: {erro}")
    return e


def situacao(antes, depois, d, usadas):
    """Uma linha por ativo: quanto era, quanto fica e o que fazer com ele. "usadas" e o que cada mudanca faz nesta combinacao."""
    por_nome = lambda itens: {n: [i for i in itens if i["ativo"] == n] for n in dict.fromkeys(i["ativo"] for i in itens)}
    a, b = por_nome(antes), por_nome(depois)
    motivo = {x["ativo"]: x["porque"] for x in d.get("nao_mexer", [])}
    def quem(mudancas):
        mexe = collections.defaultdict(list)
        for n, m in enumerate(mudancas, 1):
            for x in m.get("sai", []) + m.get("entra", []):
                if n not in mexe[x["ativo"]]: mexe[x["ativo"]].append(n)
        return mexe
    mexe, mexeria = quem(usadas), quem(d["mudancas"])
    linhas = []
    for nome in list(a) + [n for n in b if n not in a]:
        era, fica = (sum(i["valor_brl"] for i in x.get(nome, [])) for x in (a, b))
        item = (b.get(nome) or a[nome])[0]
        papeis = lambda x: {"longo prazo" if i["objetivo"] in c.LONGO_PRAZO else i["objetivo"] for i in x.get(nome, [])}
        destinos = " ".join(x["ativo"] for n in mexe.get(nome, []) for x in usadas[n - 1].get("entra", []))
        verbo = VERBOS.get(item["tipo"], "Vender")
        if item["tipo"] in PREVIDENCIA and re.search(r"[pv]gbl|previd", destinos, re.I): verbo = "Transferir"  # portabilidade nao paga imposto; resgate paga
        recebe = any(nome in destino for destino in d["comprar"].values())
        if not fica: acao = f"{verbo} tudo"
        elif not era: acao = "Comprar"
        elif fica < era - 1: acao = f"{verbo} {c.reais(era - fica)}"
        elif fica > era + 1: acao = f"Reforçar com {c.reais(fica - era)}"
        elif papeis(a) != papeis(b): acao = f"Vira {' e '.join(sorted(papeis(b)))}"
        elif recebe: acao = "Recebe os aportes"
        elif item["vencimento"] and item.get("liquidez") != "diaria": acao = f"Levar até vencer, {item['vencimento']:%m/%Y}"
        else: acao = "Fica"
        linhas.append({"ativo": nome, "classe": item["classe"], "papel": " e ".join(sorted(papeis(b) or papeis(a))), "antes": era, "depois": fica, "acao": acao, "mudancas": mexe.get(nome, []), "desligadas": [n for n in mexeria.get(nome, []) if n not in mexe.get(nome, [])], "porque": motivo.get(nome, "")})
    return linhas


def mes_de(texto, hoje):
    """Quantos meses faltam; o mes que vem e 1."""
    x = quando(texto); return max(1, (x.year - hoje.year) * 12 + x.month - hoje.month)


def dinheiro_do_mes(usadas, pessoa, hoje):
    """O que as mudancas fazem com os aportes: ([de, ate, por mes], [mes, valor, texto])."""
    aportes = pessoa.get("aporte_muda", []) + [a for m in usadas for a in (m.get("efeito") or {}).get("aporte", [])]
    recebe = [a for m in usadas for a in (m.get("efeito") or {}).get("recebe", [])]
    return ([[mes_de(a["de"], hoje), mes_de(a["ate"], hoje) if a.get("ate") else None, a["por_mes"]] for a in aportes],
            [[mes_de(a["quando"], hoje), a["valor"]] for a in recebe])


def estado(antes, d, ligadas, hoje, meta, dolar, nada=False):
    """A carteira com so algumas mudancas ligadas. Devolve (estado, erros). Com "nada", e a vida como ela e hoje:
    vale o custo de nao agir (juros da divida), mas nao o contrario de um conselho de nao fazer."""
    def vale(i, m):
        if i in ligadas: return m
        contra = m.get("se_nao") or {}
        return {} if nada and (contra.get("sai") or contra.get("entra")) else contra
    usadas = [vale(i, m) for i, m in enumerate(d["mudancas"])]
    depois, erros = aplicar(antes, usadas)
    if erros: return None, erros
    ano = lambda dia: max(1, math.ceil((dia - hoje).days / 365.25))
    eventos = [{"dia": quando(x["quando"]), "mostra": str(x["quando"]), "texto": x["texto"]} for x in d.get("eventos", []) if not x.get("mudanca") or x["mudanca"] - 1 in ligadas]
    eventos += [{"dia": quando(x["quando"]), "mostra": str(x["quando"]), "texto": f"{x['texto']}: entram {c.reais(x['valor'])}."} for m in usadas for x in (m.get("efeito") or {}).get("recebe", [])]
    eventos += [{"dia": quando(x["de"]), "mostra": str(x["de"]), "texto": f"{x['texto']}: o aporte muda {c.reais(x['por_mes'])} por mes."} for x in d["pessoa"].get("aporte_muda", []) if x.get("texto")]
    fim = hoje.replace(year=hoje.year + 60, day=min(hoje.day, 28))
    eventos += [{"dia": i["vencimento"], "mostra": str(i["vencimento"]), "texto": f"Vence {i['ativo']} ({c.reais(i['valor_brl'])} hoje)."} for i in depois if i["vencimento"] and hoje < i["vencimento"] < fim]
    classes = c.por_classe_da_meta(longo_prazo(depois), meta); fluxos, recebe = dinheiro_do_mes(usadas, d["pessoa"], hoje)
    eua, longos = sum(i["valor_brl"] for i in c.dos_eua(depois)), [i for i in depois if i["objetivo"] in c.LONGO_PRAZO]
    return {"classes": classes, "outros": c.soma([i for i in depois if i["objetivo"] not in c.LONGO_PRAZO], lambda i: i["objetivo"]),
            "parado": sum(i["valor_brl"] for i in depois if i["objetivo"] in PARADO), "custo_anual": c.custo_anual(depois)[0],
            "taxa": c.pct_de(c.custo_anual(longos)[0], sum(classes.values())),  # media do longo prazo: a projecao cobra a diferenca para a do plano
            "eua_usd": eua / dolar if dolar else None, "acoes": sum(v for k, v in classes.items() if k in c.ACOES),
            "imposto": sum(m.get("imposto") or 0 for m in usadas), "adiado": sum(m.get("imposto") or 0 for i, m in enumerate(d["mudancas"]) if i not in ligadas),
            "fluxos": fluxos, "recebe": recebe, "ativos": situacao(antes, depois, d, usadas),
            "eventos": sorted(({**x, "ano": ano(x["dia"]), "dia": str(x["dia"])} for x in eventos), key=lambda x: x["dia"]),
            # Papel sem venda diaria so sai no vencimento: a linha do tempo nao pode mexer nele antes.
            "presos": [{"classe": i["classe"], "valor": i["valor_brl"], "ano": math.ceil((i["vencimento"] - hoje).days / 365.25)} for i in depois
                       if i["vencimento"] and i["vencimento"] > hoje and c.preso(i) and i["objetivo"] in c.LONGO_PRAZO]}, []


def combinacoes(antes, d, hoje, meta, dolar):
    """Todas as combinacoes de mudancas ligadas, por numero binario (a mudanca 1 e o bit 0), e de quais cada uma depende."""
    n = len(d["mudancas"]); todas = frozenset(range(n)); calculo = {}
    for tamanho in range(n, -1, -1):  # a completa primeiro: ela transforma "tudo" em valor
        for x in itertools.combinations(range(n), tamanho): calculo[frozenset(x)] = estado(antes, d, frozenset(x), hoje, meta, dolar)
    if calculo[todas][1]: return None, None, calculo[todas][1]
    possiveis = [x for x, (e, _) in calculo.items() if e]
    depende = [[j for j in range(n) if j != i and not any(i in x and j not in x for x in possiveis)] for i in range(n)]
    erros = []
    for i in range(n):
        sem = todas - {i} - {j for j in range(n) if i in depende[j]}
        erros += [f"com a mudanca {i + 1} desligada: {e}" for e in calculo[sem][1]]
    return {sum(1 << i for i in x): e for x, (e, _) in calculo.items()}, depende, erros


def contrato(p):
    """O que o papel promete: "118% do CDI", "IPCA + 6,9%"."""
    if p["taxa"] is None or not p["indexador"]: return None
    taxa = f"{p['taxa']:g}%".replace(".", ",")
    return {"ipca": f"IPCA + {taxa}", "igpm": f"IGP-M + {taxa}", "cdi": f"{taxa} do CDI", "selic": f"{taxa} da Selic"}.get(p["indexador"], f"{taxa} ao ano")


def faltas(d, posicoes, meta, classes, nomes):
    """O que so da para conferir olhando a carteira: motivo de cada classe, imposto de cada venda, custo e pais de cada compra."""
    e, dono = [], {}
    for p in posicoes: dono.setdefault(p["ativo"], []).append(p)
    for k in [k for k in {**meta, **classes} if meta.get(k) or classes.get(k, 0) > .5]:
        x = (d.get("porque_classe") or {}).get(k)
        if not isinstance(x, dict) or not str(x.get("porque") or "").strip(): e.append(f"porque_classe: explique por que a meta de {k} e {meta.get(k, 0):g}%"); continue
        e += fundamento(x, f"porque_classe, {k}", nomes)
    for n, m in enumerate(d["mudancas"], 1):
        entram = {x.get("ativo") for x in m.get("entra", [])}
        lucro = [s["ativo"] for s in m.get("sai", []) if s.get("ativo") not in entram for p in dono.get(s.get("ativo"), []) if p["tipo"] not in PREVIDENCIA and (p["custo_brl"] or p["valor_brl"]) < p["valor_brl"] - 1]
        if lucro and not isinstance(m.get("imposto"), (int, float)): e.append(f"mudanca {n}: vende com lucro {', '.join(dict.fromkeys(lucro))}. Diga o \"imposto\", em numero (0 se for isento)")
        for x in m.get("entra", []) + (m.get("se_nao") or {}).get("entra", []):
            if x.get("ativo") in dono or x.get("objetivo") == SAIDA: continue
            if not isinstance(x.get("taxa_adm"), (int, float)): e.append(f"mudanca {n}: diga a \"taxa_adm\" de {x.get('ativo')}, em % ao ano (Tesouro: {c.CUSTODIA_TESOURO}, da custodia)")
            if x.get("classe") in c.DE_FORA and not x.get("domicilio"): e.append(f"mudanca {n}: diga o \"domicilio\" de {x.get('ativo')} (IE, US ou BR)")
    return e


def montar(d, posicoes, historico=None):
    """Confere tudo e devolve o que a pagina precisa. Erro com a lista completa do que corrigir."""
    nomes = principios()
    erros = conferir(d, nomes)
    if erros: raise c.Erro("corrija a analise antes:\n  " + "\n  ".join(erros))
    hoje, p, dolar = quando(d["data"]), d["pessoa"], (d.get("cambio") or {}).get("USD")
    meta = c.ler_meta(",".join(f"{k}={v}" for k, v in d["meta"].items()))
    acoes_meta = sum(v for k, v in meta.items() if k in c.ACOES)
    antes = [{**{k: x[k] for k in ("ativo", "classe", "tipo", "vencimento", "valor_brl", "taxa_adm", "domicilio", "moeda", "liquidez")}, "objetivo": "fgts" if x["tipo"] == "fgts" else x["objetivo"]} for x in posicoes]
    r = c.resumo(posicoes, meta, d.get("cambio"))
    if r["falta_classificar"]: erros.append(f"preencha no CSV a classe de: {', '.join(r['falta_classificar'])}")
    else: erros += faltas(d, posicoes, meta, c.por_classe_da_meta(longo_prazo(antes), meta), nomes)
    estados, depende, mais = combinacoes(antes, d, hoje, meta, dolar); erros += mais
    nomes_ativos = {x["ativo"] for x in antes}
    erros += [f"nao_mexer: \"{x.get('ativo')}\" nao esta na carteira" for x in d.get("nao_mexer", []) if x.get("ativo") not in nomes_ativos]
    erros += [f"comprar: diga em que produto vai o aporte de {k}" for k, v in meta.items() if v and not d["comprar"].get(k)]
    descida = d.get("descida") or [[p["idade"], acoes_meta]]
    if [x[0] for x in descida] != sorted({x[0] for x in descida}): erros.append("descida: as idades precisam estar em ordem, sem repetir")
    if abs(descida[0][1] - acoes_meta) > 0.01: erros.append(f"descida comeca em {descida[0][1]}% em acoes, mas a meta de hoje e {acoes_meta:g}%")
    if len(descida) > 1 and acoes_meta in (0, 100): erros.append("descida: a meta de hoje precisa ter acoes e renda fixa")
    if erros: raise c.Erro("corrija a analise antes:\n  " + "\n  ".join(erros))

    completo = estados[len(estados) - 1]; longo = sum(completo["classes"].values()); anos = p["idade_parar"] - p["idade"]
    sem_renda = max(0, (p.get("idade_outras_rendas") or 0) - p["idade_parar"])
    projecao = c.meta_financeira(p["gasto_depois"], p.get("outras_rendas") or 0, p["retirada"], longo, p["aporte"], anos, anos_sem_renda=sem_renda)
    for x in projecao["cenarios"]:
        x["patrimonio_final"] = c.projetar(longo, x["retorno_real"], anos, p["aporte"], completo["fluxos"], completo["recebe"], 0, completo["parado"], completo["adiado"])
        x["cobre_pct"] = 100 * x["patrimonio_final"] / projecao["necessario"] if projecao["necessario"] else None
    medidos = (historico or {}).get("ativos", {})
    por_nome = {**{x["ativo"]: x["ativo"] for x in antes}, **{e["ativo"]: e.get("codigo") for m in d["mudancas"] for e in m.get("entra", []) + (m.get("se_nao") or {}).get("entra", []) if e["ativo"] not in nomes_ativos}}
    return {**d, "meta": meta, "descida": descida, "calculo": {
        "versao": hashlib.sha256(json.dumps(d, sort_keys=True, default=str).encode()).hexdigest()[:12],
        "estados": estados, "depende": depende, "hoje": estado(antes, d, frozenset(), hoje, meta, dolar, nada=True)[0], "acoes_meta": acoes_meta, "projecao": projecao,
        "ordem": c.ordem_de_venda(posicoes, meta, d.get("cambio"), medidos), "historico": {n: medidos[k] for n, k in por_nome.items() if k in medidos}, "historico_de": (historico or {}).get("data"),
        "contratos": {p["ativo"]: contrato(p) for p in posicoes if p["tipo"] in PRESOS or p["tipo"].startswith("tesouro")},
        "taxas": {**{x["ativo"]: x["taxa_adm"] for x in antes}, **{e["ativo"]: e.get("taxa_adm") for m in d["mudancas"] for e in m.get("entra", []) if e["ativo"] not in nomes_ativos}},
        "queda": c.queda(longo, [a for a in (acoes_meta - 10, acoes_meta, acoes_meta + 10) if 0 <= a <= 100]),
        "queda_acoes": c.QUEDA_ACOES, "queda_ipca": c.QUEDA_IPCA, "faixa": c.FAIXA, "acoes": c.ACOES, "ipca": c.IPCA_SUPOSTO, "limite_eua": c.LIMITE_HERANCA_EUA, "limite_fgc": c.LIMITE_FGC, "previdencia": PREVIDENCIA,
        "principios": nomes, "artigos": {x["artigo"]: artigo(x["artigo"]) for x in d["mudancas"] + list((d.get("porque_classe") or {}).values())}}}


def gerar(pagina):
    """Poe os dados dentro do modelo. O < vira codigo para que nenhum texto feche a etiqueta do script."""
    dados = json.dumps(pagina, ensure_ascii=False, default=str).replace("<", "\\u003c").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
    return MODELO.read_text(encoding="utf-8").replace("__DADOS__", dados)


def principal(argv=None):
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("arquivo", help="o JSON da analise"); a.add_argument("--abrir", action="store_true", help="abre no navegador")
    a.add_argument("--milhar", choices=".,", help="separador de milhar da carteira, se for ambiguo")
    o = a.parse_args(argv)
    origem = Path(o.arquivo)
    try: d = json.loads(origem.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e: raise c.Erro(f"{origem.name} nao e um JSON valido: linha {e.lineno}, {e.msg}") from None
    if "carteira" not in d: raise c.Erro('falta "carteira": o caminho do CSV, a partir da pasta do JSON')
    posicoes, erros, _ = c.ler(origem.parent / d["carteira"], o.milhar)  # assim uma analise guardada nunca le a carteira nova
    if erros: raise c.Erro("corrija a carteira antes:\n  " + "\n  ".join(erros))
    historico = json.loads((origem.parent / d["historico"]).read_text(encoding="utf-8")) if d.get("historico") else None
    pagina = montar(d, c.em_reais(posicoes, d.get("cambio") or {}), historico)
    destino = origem.with_suffix(".html")
    destino.touch(mode=0o600); destino.write_text(gerar(pagina), encoding="utf-8")

    k = pagina["calculo"]; hoje, depois = k["hoje"], k["estados"][len(k["estados"]) - 1]; total = sum(depois["classes"].values())
    print(f"Pagina: {destino.resolve()}\n\nLongo prazo: {c.reais(sum(hoje['classes'].values()))} hoje, {c.reais(total)} depois das mudancas")
    c.tabela("Depois das mudancas", ("Classe", "Hoje", "Depois", "Meta", "Fora da faixa"),
             [(l["classe"], c.reais(hoje["classes"].get(l["classe"], 0)), f"{c.reais(l['valor'])} ({c.pct(l['atual'])})", c.pct(l["meta"], 0), "sim" if l["fora_da_faixa"] else "") for l in c.distancias(depois["classes"], pagina["meta"])])
    c.tabela("Fora do longo prazo, depois", ("Objetivo", "Valor"), [(x, c.reais(v)) for x, v in depois["outros"].items()])
    print(f"\nMeta: {c.reais(k['projecao']['necessario'])}. " + ", ".join(f"{c.pct(x['retorno_real'], 0)} ao ano cobre {c.pct(x['cobre_pct'], 0)}" for x in k["projecao"]["cenarios"]))
    c.tabela("O que vender primeiro, em cada classe que sobra", ("Classe", "Ordem", "Ativo", "Valor", "O plano diz"),
             [(l["classe"], l["ordem"], l["ativo"], c.reais(l["valor"]), next(a["acao"] for a in depois["ativos"] if a["ativo"] == l["ativo"])) for l in k["ordem"] if l["ordem"]])
    travadas = [f"{i + 1} precisa da {', '.join(str(j + 1) for j in x)}" for i, x in enumerate(k["depende"]) if x]
    if travadas: print(f"\nMudancas que dependem de outra: {'; '.join(travadas)}")
    mudos = [a["ativo"] for a in depois["ativos"] if not a["porque"] and not a["mudancas"]]
    if mudos: print(f"AVISO: a pagina nao diz por que estes ficam. Explique em nao_mexer: {', '.join(mudos)}")
    soltos = [a["ativo"] for a in depois["ativos"] if a["depois"] and a["papel"] == "longo prazo" and a["acao"] == "Fica" and not pagina["meta"].get("acoes_globais" if a["classe"] in c.DE_FORA else a["classe"])]
    if soltos: print(f"AVISO: estao fora da meta e ficam. Confirme que e de proposito, e que nao_mexer diz o limite ou a data: {', '.join(soltos)}")
    if not k["historico"]: print("AVISO: sem rentabilidade. Rode historico.py e ponha o arquivo em \"historico\"")
    if o.abrir and not webbrowser.open(destino.resolve().as_uri()): print("Nao consegui abrir o navegador. Abra o arquivo acima.")


if __name__ == "__main__":
    try: principal()
    except (c.Erro, FileNotFoundError) as e: sys.exit(f"ERRO: {e}")
