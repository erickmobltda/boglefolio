#!/usr/bin/env python3
"""Transforma a analise (JSON) numa pagina que abre no navegador, sem internet. So usa a biblioteca padrao.

  python3 ferramentas/pagina.py perfil/maria/analises/2026-12-29.json --abrir

O formato do JSON esta em .claude/skills/analisar-carteira/relatorio.md, com um exemplo em exemplos/bruno/analise.json.
A carteira "depois" nunca e escrita a mao: sai das vendas e compras de cada mudanca.
"""
import argparse, collections, datetime, hashlib, json, math, re, sys, webbrowser
from pathlib import Path

import carteira as c

R = Path(__file__).resolve().parent.parent
MODELO = Path(__file__).resolve().parent / "pagina.html"
MAX_MUDANCAS, MAX_VEREDITO = 5, 140
TEXTOS_MUDANCA = ("titulo", "problema", "porque", "teoria", "custo", "evita", "quando", "mudaria_de_ideia")
DECISOES = ("adoto", "duvida", "nao")
PREVIDENCIA = ("pgbl", "vgbl", "previdencia_empresa")
VERBOS = {"conta": "Usar", "fgts": "Sacar", **dict.fromkeys(PREVIDENCIA, "Resgatar")}
PRESOS = c.COBERTOS_FGC | c.CREDITO_PRIVADO
SAIDA = "saida"  # objetivo do dinheiro que deixa a carteira: divida quitada, imposto pago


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
            if objetivo != SAIDA: itens.append({"ativo": e["ativo"], "classe": classe, "objetivo": objetivo, "valor_brl": e["valor"], "tipo": (igual or {}).get("tipo", ""), "vencimento": (igual or {}).get("vencimento")})
        if (m.get("sai") or m.get("entra")) and abs(saiu - entrou) > max(1, saiu / 200):
            erros.append(f"mudanca {n}: sai {c.reais(saiu)} e entra {c.reais(entrou)}. Os dois lados precisam bater; imposto e divida quitada entram com objetivo \"{SAIDA}\"")
    return [i for i in itens if i["valor_brl"] > 0.5], erros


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
    for i, x in enumerate(d["mudancas"] + d.get("de_acordo", []), 1):
        onde = f"mudanca {i}" if i <= len(d["mudancas"]) else f"de_acordo {i - len(d['mudancas'])}"
        e += [f"{onde}: falta \"{k}\"" for k in (TEXTOS_MUDANCA if i <= len(d["mudancas"]) else ("ponto", "porque")) if not str(x.get(k) or "").strip()]
        if x.get("principio") not in nomes: e.append(f"{onde}: principio precisa ser um numero de 1 a {len(nomes)}, da tabela de brasil/filosofia-no-brasil.md")
        if i > len(d["mudancas"]): continue
        if not re.fullmatch(r"(wiki|brasil)(/[\w-]+)+\.md", str(x.get("artigo"))) or not (R / x["artigo"]).is_file(): e.append(f"{onde}: artigo \"{x.get('artigo')}\" nao existe em wiki/ ou brasil/")
        if x.get("decisao") and x["decisao"] not in DECISOES: e.append(f"{onde}: decisao precisa ser {', '.join(DECISOES)}")
        try: x.get("prazo") and quando(x["prazo"])
        except c.Erro as erro: e.append(f"{onde}, prazo: {erro}")
    return e


def situacao(antes, depois, d):
    """Uma linha por ativo: quanto era, quanto fica e o que fazer com ele."""
    por_nome = lambda itens: {n: [i for i in itens if i["ativo"] == n] for n in dict.fromkeys(i["ativo"] for i in itens)}
    a, b = por_nome(antes), por_nome(depois)
    motivo = {x["ativo"]: x["porque"] for x in d.get("nao_mexer", [])}
    mexe = collections.defaultdict(list)
    for n, m in enumerate(d["mudancas"], 1):
        for x in m.get("sai", []) + m.get("entra", []):
            if n not in mexe[x["ativo"]]: mexe[x["ativo"]].append(n)
    linhas = []
    for nome in list(a) + [n for n in b if n not in a]:
        era, fica = (sum(i["valor_brl"] for i in x.get(nome, [])) for x in (a, b))
        item = (b.get(nome) or a[nome])[0]
        papeis = lambda x: {"longo prazo" if i["objetivo"] in c.LONGO_PRAZO else i["objetivo"] for i in x.get(nome, [])}
        destinos = " ".join(x["ativo"] for n in mexe.get(nome, []) for x in d["mudancas"][n - 1].get("entra", []))
        verbo = VERBOS.get(item["tipo"], "Vender")
        if item["tipo"] in PREVIDENCIA and re.search(r"[pv]gbl|previd", destinos, re.I): verbo = "Transferir"  # portabilidade nao paga imposto; resgate paga
        recebe = any(nome in destino for destino in d["comprar"].values())
        if not fica: acao = f"{verbo} tudo"
        elif not era: acao = "Comprar"
        elif fica < era - 1: acao = f"{verbo} {c.reais(era - fica)}"
        elif fica > era + 1: acao = f"Reforçar com {c.reais(fica - era)}"
        elif papeis(a) != papeis(b): acao = f"Vira {' e '.join(sorted(papeis(b)))}"
        elif recebe: acao = "Recebe os aportes"
        elif item["vencimento"]: acao = f"Levar até vencer, {item['vencimento']:%m/%Y}"
        else: acao = "Fica"
        linhas.append({"ativo": nome, "classe": item["classe"], "papel": " e ".join(sorted(papeis(b) or papeis(a))), "antes": era, "depois": fica, "acao": acao, "mudancas": mexe.get(nome, []), "porque": motivo.get(nome, "")})
    return linhas


def montar(d, posicoes):
    """Confere tudo e devolve o que a pagina precisa. Erro com a lista completa do que corrigir."""
    nomes = principios()
    erros = conferir(d, nomes)
    if erros: raise c.Erro("corrija a analise antes:\n  " + "\n  ".join(erros))
    hoje, p = quando(d["data"]), d["pessoa"]
    meta = c.ler_meta(",".join(f"{k}={v}" for k, v in d["meta"].items()))
    acoes_meta = sum(v for k, v in meta.items() if k in c.ACOES)
    antes = [{"ativo": x["ativo"], "classe": x["classe"], "tipo": x["tipo"], "vencimento": x["vencimento"], "valor_brl": x["valor_brl"],
              "objetivo": "fgts" if x["tipo"] == "fgts" else x["objetivo"]} for x in posicoes]
    r = c.resumo(posicoes, meta, d.get("cambio"))
    if r["falta_classificar"]: erros.append(f"preencha no CSV a classe de: {', '.join(r['falta_classificar'])}")
    depois, mais = aplicar(antes, d["mudancas"]); erros += mais
    nomes_ativos = {x["ativo"] for x in antes}
    erros += [f"nao_mexer: \"{x.get('ativo')}\" nao esta na carteira" for x in d.get("nao_mexer", []) if x.get("ativo") not in nomes_ativos]
    erros += [f"comprar: diga em que produto vai o aporte de {k}" for k, v in meta.items() if v and not d["comprar"].get(k)]
    descida = d.get("descida") or [[p["idade"], acoes_meta]]
    if [x[0] for x in descida] != sorted({x[0] for x in descida}): erros.append("descida: as idades precisam estar em ordem, sem repetir")
    if abs(descida[0][1] - acoes_meta) > 0.01: erros.append(f"descida comeca em {descida[0][1]}% em acoes, mas a meta de hoje e {acoes_meta:g}%")
    if len(descida) > 1 and acoes_meta in (0, 100): erros.append("descida: a meta de hoje precisa ter acoes e renda fixa")
    if erros: raise c.Erro("corrija a analise antes:\n  " + "\n  ".join(erros))

    fim = hoje.replace(year=hoje.year + 60, day=min(hoje.day, 28))
    eventos = [{"dia": quando(x["quando"]), "mostra": str(x["quando"]), "texto": x["texto"]} for x in d.get("eventos", [])]
    eventos += [{"dia": i["vencimento"], "mostra": str(i["vencimento"]), "texto": f"Vence {i['ativo']} ({c.reais(i['valor_brl'])} hoje)."} for i in depois if i["vencimento"] and hoje < i["vencimento"] < fim]
    for x in eventos: x["ano"] = max(1, math.ceil((x["dia"] - hoje).days / 365.25)); x["dia"] = str(x["dia"])
    # Papel sem venda diaria so sai no vencimento: a linha do tempo nao pode mexer nele antes.
    presos = [{"classe": i["classe"], "valor": i["valor_brl"], "ano": math.ceil((i["vencimento"] - hoje).days / 365.25)} for i in depois
              if i["vencimento"] and i["vencimento"] > hoje and i["tipo"] in PRESOS and i["objetivo"] in c.LONGO_PRAZO]
    classes_antes, classes_depois = (c.por_classe_da_meta(longo_prazo(x), meta) for x in (antes, depois))
    sem_renda = max(0, (p.get("idade_outras_rendas") or 0) - p["idade_parar"])
    longo = sum(classes_depois.values())
    projecao = c.meta_financeira(p["gasto_depois"], p.get("outras_rendas") or 0, p["retirada"], longo, p["aporte"], p["idade_parar"] - p["idade"], anos_sem_renda=sem_renda)
    outros = c.soma([i for i in depois if i["objetivo"] not in c.LONGO_PRAZO], lambda i: i["objetivo"])
    return {**d, "meta": meta, "descida": descida, "calculo": {
        "versao": hashlib.sha256(json.dumps(d, sort_keys=True, default=str).encode()).hexdigest()[:12],
        "antes": classes_antes, "depois": classes_depois, "acoes_meta": acoes_meta, "outros": outros,
        "outros_antes": c.soma([i for i in antes if i["objetivo"] not in c.LONGO_PRAZO], lambda i: i["objetivo"]),
        "custo_anual": r["custo_anual"], "presos": presos, "ativos": situacao(antes, depois, d), "projecao": projecao,
        "eventos": sorted(eventos, key=lambda x: x["dia"]),
        "queda": c.queda(longo, [a for a in (acoes_meta - 10, acoes_meta, acoes_meta + 10) if 0 <= a <= 100]),
        "queda_acoes": c.QUEDA_ACOES, "queda_ipca": c.QUEDA_IPCA, "faixa": c.FAIXA, "acoes": c.ACOES,
        "principios": nomes, "artigos": {m["artigo"]: artigo(m["artigo"]) for m in d["mudancas"]}}}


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
    pagina = montar(d, c.em_reais(posicoes, d.get("cambio") or {}))
    destino = origem.with_suffix(".html")
    destino.touch(mode=0o600); destino.write_text(gerar(pagina), encoding="utf-8")

    k = pagina["calculo"]; total = sum(k["depois"].values())
    print(f"Pagina: {destino.resolve()}\n\nLongo prazo: {c.reais(sum(k['antes'].values()))} hoje, {c.reais(total)} depois das mudancas")
    c.tabela("Depois das mudancas", ("Classe", "Hoje", "Depois", "Meta", "Fora da faixa"),
             [(l["classe"], c.reais(k["antes"].get(l["classe"], 0)), f"{c.reais(l['valor'])} ({c.pct(l['atual'])})", c.pct(l["meta"], 0), "sim" if l["fora_da_faixa"] else "") for l in c.distancias(k["depois"], pagina["meta"])])
    c.tabela("Fora do longo prazo, depois", ("Objetivo", "Valor"), [(x, c.reais(v)) for x, v in k["outros"].items()])
    print(f"\nMeta: {c.reais(k['projecao']['necessario'])}. " + ", ".join(f"{c.pct(x['retorno_real'], 0)} ao ano cobre {c.pct(x['cobre_pct'], 0)}" for x in k["projecao"]["cenarios"]))
    mudos = [a["ativo"] for a in k["ativos"] if not a["porque"] and not a["mudancas"]]
    if mudos: print(f"AVISO: a pagina nao diz por que estes ficam. Explique em nao_mexer: {', '.join(mudos)}")
    if o.abrir and not webbrowser.open(destino.resolve().as_uri()): print("Nao consegui abrir o navegador. Abra o arquivo acima.")


if __name__ == "__main__":
    try: principal()
    except (c.Erro, FileNotFoundError) as e: sys.exit(f"ERRO: {e}")
