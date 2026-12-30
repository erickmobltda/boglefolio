#!/usr/bin/env python3
"""Converte o XML do Special:Export da wiki do Bogleheads em Markdown + indices.

  pip install mwparserfromhell defusedxml   (e pandoc >= 3.15 instalado)
  python3 ferramentas/converter_xml.py Bogleheads-XXXX.xml .

O destino de cada artigo vem de ferramentas/classificacao.tsv (titulo, destino, uso):
  destino  pasta relativa a raiz, ou "apagar"
  uso      direto (vale no Brasil) | conceito (a ideia vale, produtos e impostos sao dos EUA) | nao
"""
import collections, hashlib, json, os, re, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import quote
import mwparserfromhell as mw
from defusedxml.ElementTree import parse

WIKI = "https://www.bogleheads.org/wiki/"
AQUI = Path(__file__).resolve().parent
MARCA = "\ue000"  # sinaliza celula de cabecalho para o tabelas.lua
AVISO = {
    "conceito": "> **Uso no Brasil:** o conceito vale, mas os produtos, contas e impostos citados são dos EUA. Para regras e produtos brasileiros, use `brasil/`.",
    "nao": "> **Arquivo:** conteúdo específico de outro país ou sem uso direto no Brasil. Não aplique a residente no Brasil.",
}
AVISO_TITULO = {
    "Investing from Brazil": "> **DESATUALIZADO (dados de 2020).** Não use como regra. Veja `brasil/auditoria-artigo-original.md` e `brasil/regras-2027.md`.",
}
# redirecionamentos da wiki que nao vem no export
APELIDOS = {
    "ira": "Individual Retirement Arrangement", "exchange-traded funds": "Exchange-traded fund", "etf": "Exchange-traded fund",
    "etfs": "Exchange-traded fund", "tips": "Treasury Inflation Protected Security",
    "treasury inflation protected securities": "Treasury Inflation Protected Security", "roth ira conversion": "Roth conversion",
    "backdoor roth ira": "Backdoor Roth", "529 plans": "529 plan", "stock": "Stock basics", "stocks": "Stock basics",
    "principles of tax-efficient fund placement": "Tax-efficient fund placement", "target date retirement funds": "Target date funds",
    "cd": "Certificate of deposit", "bogleheads investment philosophy": "Bogleheads® investment philosophy", "bond": "Bond basics",
    "bonds": "Bond basics", "vanguard": "The Vanguard Group", "treasury bonds": "Treasury bond", "nav": "Net asset value",
    "reit": "Real estate investment trust", "reits": "Real estate investment trust", "expense ratio": "Expense ratios",
    "duration": "Bond basics", "orders": "Order", "closed end funds": "Closed-end funds", "aa": "Asset allocation",
    "mutual funds": "Mutual fund", "index funds": "Index fund", "sepp:substantially equal periodic payments": "Substantially equal periodic payments",
    "irmaa": "Income-Related Monthly Adjustment Amount (IRMAA)", "faq on vanguard international funds": "Vanguard international funds FAQ",
    "bogleheads": "The Bogleheads®", "the bogleheads": "The Bogleheads®", "safe withdrawal rate": "Safe withdrawal rates",
    "risk tolerance questionnaire": "Assessing risk tolerance", "hsa": "Health savings account", "tsp": "Thrift Savings Plan",
    "cash equivalents": "Cash equivalent", "certificates of deposit": "Certificate of deposit", "money market": "Money markets",
}
usados, perdidos = collections.Counter(), collections.Counter()


def classificacao():
    linhas = (AQUI / "classificacao.tsv").read_text(encoding="utf-8").splitlines()[1:]
    return {t: (d, u) for t, d, u in (l.split("\t") for l in linhas)}


def modelo(t, titulo):
    nome = re.sub(r"\s+", " ", str(t.name)).strip().lower().replace("_", " ")
    usados[nome] += 1
    pos = [str(p.value).strip() for p in t.params if not p.showkey]
    kv = {str(p.name).strip().lower(): str(p.value).strip() for p in t.params}
    g = lambda *ks: next((kv[k] for k in ks if kv.get(k)), "")
    if nome.startswith(("pagename", "fullpagename")): return titulo
    if nome.startswith("#tag:ref"):
        corpo = pos[0] if pos else " = ".join(next(((k, v) for k, v in ((str(p.name).strip(), str(p.value).strip()) for p in t.params) if k not in ("name", "group")), ()))
        return f"<ref>{str(t.name).split(':', 1)[1].split('|')[0][3:].strip() or corpo}</ref>"
    if nome == "twr":  # retencao total de imposto: formula publicada no proprio artigo
        l1, l2, y, ter = (float(g(k)) for k in ("l1tw", "l2tw", "yield", "ter"))
        return f"{y * l1 / 100 + (y * (1 - l1 / 100) - ter) * l2 / 100:.3f}%"
    if nome.startswith("#ifexist"): return pos[-1] if pos else ""
    if nome.startswith("#widget:youtube"): return f"[https://www.youtube.com/watch?v={g('id')} Video]" if g("id") else ""
    if nome.startswith("cite") or nome == "citation":
        tit, url = g("title", "chapter") or "fonte", g("url")
        quem = g("author", "author1", "last", "last1")
        rot = f"[{url} {tit}]" if url else f"''{tit}''"
        return ", ".join(x for x in (quem, rot, g("publisher", "work", "journal", "website"), g("date", "year")) if x)
    if nome in ("forum link", "forum post", "madsinger report"):
        n, p = g("t"), g("p")
        url = "https://www.bogleheads.org/forum/viewtopic.php?" + (f"t={n}" if n else f"p={p}")
        return f"[{url} {g('title') or 'Forum Bogleheads'}]"
    if nome in ("plain link", "plainlink"):
        url, rot = g("url", "1"), g("name", "2") or "link"
        return f"[{'https:' + url if url.startswith('//') else url} {rot}]"
    if nome in ("main", "main article", "see also", "see", "further"):
        return "\n''See also: " + ", ".join(f"[[{x}]]" for x in pos if x) + "''\n"
    if nome == "for": return f"\n''For {pos[0]}, see [[{pos[1]}]].''\n" if len(pos) > 1 else ""
    if nome in ("blockquote", "quotation", "quote", "cquote"):
        return f"\n<blockquote>\n{g('title')}\n\n{g('quote', 'text', '1')}\n</blockquote>\n"
    if nome in ("notice", "warning", "note", "tip", "caution", "important"):
        return f"\n'''{nome.capitalize()}:''' {g('1', 'text')}\n"
    if nome == "update": return "\n'''Wiki notice:''' this page is flagged as out of date at the source.\n"
    if nome in ("hlist", "ubl", "unbulleted list"): return ", ".join(pos)
    if nome == "flatlist": return "\n" + (pos[0] if pos else "") + "\n"
    if nome in ("isin", "mf", "vf", "mstarfundlink", "etf", "ticker", "url", "date"): return pos[0] if pos else ""
    if nome in ("sfn", "harvnb", "harv"):
        ref = " ".join(pos) + (f", p. {g('p', 'pp')}" if g("p", "pp") else "")
        return f"<ref>{ref}</ref>" if nome == "sfn" else ref
    if nome in ("dead link", "broken link"): return " (link quebrado)"
    if nome == "!": return "|"
    if nome == "0": return ""
    if nome in ("nowrap", "trim", "hatnote", "tooltip", "abbr", "small", "center", "code"): return pos[0] if pos else ""
    if nome == "color": return pos[-1] if pos else ""
    if nome.startswith(":") and g("q"):  # paginas de perguntas frequentes
        return f"\n\n'''{g('q')}'''\n\n{g('a')}" + (f" See: {g('see')}" if g("see") else "") + "\n"
    if nome.startswith(":") and g("title") and len(pos) > 1:
        return "\n=== " + re.sub(r"\[\[File:[^\]]*\]\]", "", g("title")).strip() + " ===\n" + "\n".join(pos[1:]) + "\n"
    if nome.startswith(":") and g("isin"):  # linhas de tabela geradas por modelo (lista de ETFs)
        return "\n* " + "; ".join(f"{k}: {v}" for k, v in kv.items() if v and not k.isdigit()) + "\n"
    if nome.startswith((":", "#widget:google", "spreadsheet")):
        return "\n''(Embedded table or spreadsheet: not included in the export, see the source.)''\n"
    if pos or kv: perdidos[nome] += 1
    return ""


def notas(s):
    """Repete o conteudo das notas reutilizadas (<ref name=x />) e poe notas aninhadas entre parenteses."""
    def nome(tag):
        m = re.search(r"name\s*=\s*(\"[^\"]*\"|'[^']*'|[^\s/>]+)", tag)
        return m[1].strip("\"' ").lower() if m else ""
    defs, saida, prof, nota, rotulo = {}, [], 0, [], ""
    for tk in re.split(r"(<ref\b[^>]*>|</ref\s*>)", s, flags=re.I):
        destino = nota if prof else saida
        if re.match(r"<ref\b", tk, re.I):
            if tk.rstrip("> ").endswith("/"):
                if not prof and nome(tk): saida.append(("usa", nome(tk)))
            elif prof: prof += 1; nota.append(" (")
            else: prof, nota, rotulo = 1, [], nome(tk)
        elif re.match(r"</ref", tk, re.I):
            if prof > 1: prof -= 1; nota.append(")")
            elif prof:
                txt = "".join(nota)
                if "{|" in txt:  # tabela dentro de nota: vira texto corrido
                    txt = re.sub(r"^\s*(?:\{\||\|\}|\|-|\|\+).*$", ";", txt, flags=re.M)
                    txt = re.sub(r"^\s*[|!](?:[^\[\]|\n]*=[^\[\]|\n]*\|)?", ", ", txt, flags=re.M).replace("||", ", ")
                    txt = re.sub(r"(?:\s*[;,]\s*)*;(?:\s*[;,]\s*)*", "; ", txt)
                prof, txt = 0, re.sub(r"\s*\n\s*", " ", txt).strip()
                if txt and rotulo: defs.setdefault(rotulo, txt)
                saida.append(("nota", txt) if txt else ("usa", rotulo))
        else: destino.append(tk)
    if prof: saida.append("".join(nota))  # nota sem fechamento na origem
    s = "".join(x if isinstance(x, str) else f"<ref>{x[1]}</ref>" if x[0] == "nota" else f"<ref>{defs[x[1]]}</ref>" if x[1] in defs else "" for x in saida)
    return re.sub(r"<references[^>/]*>.*?</references>|<references[^>]*>", "", s, flags=re.S)


ATRIB = re.compile(r"^\s*(?:[\w-]+\s*=\s*(?:\"[^\"|]*\"?|'[^'|]*'?|[^\s|\"']+)\s*)+$")


def tabelas(s):
    """Deixa a tabela facil para o pandoc: so rowspan/colspan nos atributos e celulas '!' marcadas."""
    def celula(c, cab):
        atrib, sep, resto = c.partition("|")
        if sep and "=" in atrib and ATRIB.match(atrib):
            spans = " ".join(f'{k}="{v}"' for k, v in re.findall(r"(rowspan|colspan)\s*=\s*[\"']?\s*(\d+)", atrib, re.I))
            c = (spans + "|" if spans else "") + (MARCA if cab else "") + resto
            return c
        return (MARCA if cab else "") + c
    out, prof = [], 0
    for l in s.split("\n"):
        x = l.lstrip(" :")
        if x.startswith("{|"):
            prof += 1; out += ["", "{|"] if prof == 1 or not out[-1].startswith("|") else ["{|"]; continue
        if prof and x.startswith("|}"):
            prof -= 1; out.append("|}")
            if x[2:].strip(): out += ["", x[2:]] if prof == 0 else [x[2:]]
            elif prof == 0: out.append("")
            continue
        if prof and x.startswith("|-"):  # linha vazia no inicio faz o pandoc perder a tabela inteira
            if out[-1] not in ("|-", "{|") and not out[-1].startswith("|+"): out.append("|-")
            continue
        if prof and x.startswith("|+"):
            atrib, sep, resto = x[2:].partition("|")
            out.append("|+" + (resto if sep and ATRIB.match(atrib) else x[2:]).replace("'''", "")); continue
        if prof and x[:1] in ("!", "|"):
            cab = x[0] == "!"
            l = "|" + "||".join(" " + c if c[:1] in ("-", "+", "}") else c  # "||-5%" viraria nova linha da tabela
                                for c in (celula(c, cab) for c in re.split(r"!!|\|\|" if cab else r"\|\|", x[1:])))
        out.append(l)
    return "\n".join(out)


def figura(m):
    """A imagem nao vem no export; a legenda explicativa fica."""
    if m[1].lower() == "category": return ""
    partes = re.split(r"\|(?![^\[]*\])", m[2])
    leg = partes[-1].strip() if len(partes) > 1 else ""
    if len(leg) < 25 or re.match(r"(?:link|alt|upright|class|lang)\s*=|\d+\s*(?:x\s*\d+)?px", leg, re.I): return ""
    return " (Figure, image not included: " + re.sub(r"\s*\n\s*", " ", leg) + ") "


def limpar(texto, titulo):
    texto = re.sub(r"<!--.*?-->|<includeonly>.*?</includeonly>|<gallery\b.*?</gallery>", "", texto, flags=re.S | re.I)
    cod = mw.parse(texto)
    for _ in range(8):
        ts = [t for t in cod.filter_templates() if not any(p.value.filter_templates() for p in t.params)]
        if not ts: break
        for t in ts:
            try: cod.replace(t, modelo(t, titulo))
            except ValueError: pass
        cod = mw.parse(str(cod))
    s = str(cod)
    s = re.sub(r"\[\[\s*(File|Image|Category)\s*:((?:[^\[\]]|\[\[[^\]]*\]\]|\[[^\[\]]*\])*)\]\]", figura, s, flags=re.I)
    s = re.sub(r"\[\[\s*:\s*Category\s*:([^|\]]+)\|([^\]]*)\]\]", r"\2", s, flags=re.I)
    s = re.sub(r"__(NO|FORCE)?(TOC|EDITSECTION)__", "", s)
    s = re.sub(r"\[(\w{2,6}) \1\]", r"\1", s)  # [{{Vf|VTI}} VTI]
    s = re.sub(r"\[\w{2,6} link\]", "", s)
    s = re.sub(r"</?(?:div|includeonly|noinclude|onlyinclude|center|span|small)\b[^>]*>", "", s, flags=re.I)
    return tabelas(notas(s))


def slug(t):
    return re.sub(r"[^a-z0-9]+", "-", t.lower().replace("&", " and ")).strip("-")[:80].strip("-") or "x"


def acabar(md):
    """Limpa o Markdown: tabelas sem preenchimento, notas repetidas unificadas, secoes vazias fora."""
    md = md.replace(MARCA, "")
    linhas = []
    for l in md.split("\n"):
        if l.startswith("|"):
            l = re.sub(r"(?<!\\) {2,}", " ", l)
            if re.fullmatch(r"[|\-: ]+", l): l = re.sub(r"-{3,}", "---", l)
        linhas.append(l)
    md = re.sub(r"^(?:\\|&nbsp;)$\n?", "", "\n".join(linhas), flags=re.M)
    vistos, troca = {}, {}
    def nota(m):
        n, txt = m[1], m[2].strip()
        if txt in vistos and "\n" not in txt: troca[n] = vistos[txt]; return ""
        vistos.setdefault(txt, n); return m[0]
    md = re.sub(r"^\[\^(\d+)\]:([^\n]*)\n?", nota, md, flags=re.M)
    md = re.sub(r"\[\^(\d+)\](?!:)", lambda m: f"[^{troca.get(m[1], m[1])}]", md)
    for _ in range(2):
        md = re.sub(r"^#{2,6} (?:Notes|References|Footnotes|Notes and references)\s*\n+(?=#{1,6} |\[\^|\Z)", "", md, flags=re.M | re.I)
    return re.sub(r"\n{3,}", "\n\n", md).strip() + "\n"


def resumo(md):
    """Primeira frase do artigo, para o indice."""
    corpo = re.sub(r"^\[\^\d+\]:.*$", "", md, flags=re.M)
    for par in corpo.split("\n\n"):
        p = par.strip()
        if not p or p[0] in "#|>-*\\" and not p.startswith("**") or p.startswith(("*See also", "*For ", "For a full discussion", "**Notice", "**Warning", "**Wiki notice", "*(Embedded")): continue
        p = re.sub(r"\[\^\d+\]", "", re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", p)).replace("**", "").replace("\\", "").replace("\n", " ")
        if len(p) < 25: continue
        f = re.split(r"(?<=[a-z0-9)\"”])\. (?=[A-Z])", p)[0].rstrip(". ")
        return f if len(f) <= 170 else f[:167].rsplit(" ", 1)[0] + "..."
    return ""


def main(xml, raiz_saida):
    saida, cls = Path(raiz_saida).resolve(), classificacao()
    raiz = parse(xml).getroot(); ns = raiz.tag.split("}")[0] + "}"
    pags, novos, usados_slug = [], [], set()
    for p in raiz.iter(ns + "page"):
        tit, txt = p.findtext(ns + "title"), p.findtext(f"{ns}revision/{ns}text") or ""
        if tit not in cls: novos.append(tit)
        dest, uso = cls.get(tit, ("arquivo/novos", "nao"))
        if dest == "apagar": continue
        cats = {c.strip().replace("\u200f", "").replace("\u200e", "").lower()
                for c in re.findall(r"\[\[\s*Category:\s*([^\]|]+)", txt, re.I)}
        s = slug(tit)
        if s in usados_slug: s += "-" + hashlib.sha1(tit.encode()).hexdigest()[:4]
        usados_slug.add(s)
        pags.append(dict(t=tit, x=txt, d=(p.findtext(f"{ns}revision/{ns}timestamp") or "")[:10], c=cats, g=dest, u=uso, s=s))
    onde = {p["t"].lower(): p for p in pags}
    onde.update({p["t"].lower().replace("®", ""): p for p in pags})
    for a, t in APELIDOS.items():
        if t.lower() in onde: onde.setdefault(a, onde[t.lower()])

    def pandoc(w):
        return subprocess.run(["pandoc", "-f", "mediawiki", "-t", "gfm-raw_html", "--wrap=none", f"--lua-filter={AQUI / 'tabelas.lua'}"],
                              input=w, capture_output=True, text=True, timeout=120)

    def feito(p):
        w = limpar(p["x"], p["t"]); r = pandoc(w)
        if r.returncode:  # atributos de tabela malformados: tira os estilos e tenta de novo
            w = re.sub(r"^(\s*:*\s*\{\|).*$", r"\1", w, flags=re.M)
            w = re.sub(r"^(\s*\|-).*$", r"\1", w, flags=re.M)
            r = pandoc(w)
            if r.returncode:  # ultimo recurso: tabela vira texto simples
                r = pandoc(re.sub(r"^\s*:*\s*(\{\||\|\}|\|-|\|\+|[|!])", "\n", w, flags=re.M))
                if not r.returncode: simples.append(p["t"])
        if r.returncode: r = pandoc(re.sub(r"<[^>\n]*>|[{}]", "", w))  # marcacao quebrada na origem
        if r.returncode: return p, None, r.stderr[:200]
        def link(m):
            alvo = re.sub(r"%([0-9A-Fa-f]{2})", lambda h: chr(int(h[1], 16)), m[1]).replace("_", " ").replace("&nbsp;", " ")
            base, _, _anc = alvo.partition("#")
            if not base: return m[0]
            for pre, site in (("wikipedia:", "https://en.wikipedia.org/wiki/"), ("finiki:", "https://www.finiki.org/wiki/")):
                if base.lower().lstrip(": ").startswith(pre):
                    return f"]({site}{quote(base.split(':', 1 + base.startswith(':'))[-1].strip().replace(' ', '_'))})"
            k = re.sub(r"\s+", " ", base.strip()).lower()
            d = onde.get(k) or onde.get(k.replace("®", "")) or onde.get(k.rstrip("s")) or onde.get(k + "s")
            if d: return f"]({os.path.relpath(f'{d['g']}/{d['s']}.md', p['g'])})"
            return f"]({WIKI}{quote(base.strip().replace(' ', '_'), safe='/:')})"
        md = re.sub(r"\[ +(?=\S)", "[", r.stdout)
        return p, acabar(re.sub(r"\]\((?!https?:|//|#|mailto:|ftp:)([^()\s]+)\)", link, md)), ""

    for d in sorted({p["g"].split("/")[0] for p in pags}): shutil.rmtree(saida / d, ignore_errors=True)
    erros, simples, linhas, tot = [], [], collections.defaultdict(list), collections.Counter()
    with ThreadPoolExecutor(os.cpu_count() or 8) as ex:
        for p, md, e in ex.map(feito, pags):
            if md is None: erros.append((p["t"], e)); continue
            (saida / p["g"]).mkdir(parents=True, exist_ok=True)
            cab = {"titulo": p["t"], "fonte": WIKI + quote(p["t"].replace(" ", "_")), "revisado_em": p["d"], "licenca": "CC BY-SA 4.0",
                   "uso_no_brasil": p["u"], "categorias": sorted(p["c"])}
            aviso = AVISO_TITULO.get(p["t"]) or AVISO.get(p["u"], "")
            txt = "---\n" + "\n".join(f"{k}: {json.dumps(v, ensure_ascii=False)}" for k, v in cab.items()) + f"\n---\n\n# {p['t']}\n\n" + (aviso + "\n\n" if aviso else "") + md
            (saida / p["g"] / f"{p['s']}.md").write_text(txt, encoding="utf-8")
            tk = len(txt) // 4; tot[p["g"]] += tk
            r = resumo(md) if p["g"].startswith("wiki/") else ""
            linhas[p["g"]].append((p["t"], f"- [{p['t']}]({p['s']}.md) | {p['u']} | ~{tk}" + (f" | {r}" if r else "")))
    for g, ls in linhas.items():
        ativo = g.startswith("wiki/")
        cab = f"# {g}: {len(ls)} artigos, ~{tot[g]} tokens\n\n" + ("artigo | uso no Brasil | tokens | sobre o que é\n\n" if ativo else "Conteúdo arquivado: não aplicar a residente no Brasil.\n\n")
        (saida / g / "INDICE.md").write_text(cab + "\n".join(l for _, l in sorted(ls, key=lambda x: x[0].lower())) + "\n", encoding="utf-8")
    for topo in sorted({g.split("/")[0] for g in linhas}):
        gs = sorted(g for g in linhas if g.startswith(topo + "/"))
        (saida / topo / "INDICE.md").write_text(f"# {topo}\n\n| Pasta | Artigos | Tokens |\n|---|---|---|\n" + "\n".join(
            f"| [{g.split('/')[1]}]({g.split('/')[1]}/INDICE.md) | {len(linhas[g])} | ~{tot[g]} |" for g in gs) + "\n", encoding="utf-8")
    for g in sorted(linhas): print(f"{len(linhas[g]):4} {tot[g]:7} {g}")
    print("erros", len(erros), erros[:9]); print("tabela virou texto:", simples); print("sem classificacao:", novos)
    print("modelos sem conversao", perdidos.most_common(20))


if __name__ == "__main__":
    main(*sys.argv[1:3])
