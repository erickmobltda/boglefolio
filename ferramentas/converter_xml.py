#!/usr/bin/env python3
"""Converte o XML do Special:Export da wiki do Bogleheads em Markdown + indice.

  pip install mwparserfromhell defusedxml   (e pandoc instalado)
  python3 converter_xml.py Bogleheads-XXXX.xml PASTA_SAIDA
"""
import collections, hashlib, json, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import quote
import mwparserfromhell as mw
from defusedxml.ElementTree import parse

WIKI = "https://www.bogleheads.org/wiki/"
C_FORA = {"non-us domiciles", "european union", "united kingdom", "japan", "taiwan", "ireland", "canada", "australia",
          "belgium", "brazil", "bulgaria", "germany", "india", "italy", "new zealand", "singapore", "spain", "netherlands"}
C_META = {"wiki annual reports", "google docs.spreadsheets", "wiki policies", "templates", "vanguard sec filings",
          "anniversaries", "annual updates", "video", "outofdate"}
C_EUA = {"tax considerations", "pages requiring annual tax updates", "employer provided retirement plans", "iras",
         "thrift savings plan", "employer provided benefit plans", "529 plans", "social security", "estate planning",
         "health insurance", "coverdell education savings accounts", "stretch ira", "split-interest gifts", "us expat",
         "charitable giving", "liability insurance", "pages not intended for non-us investors", "education savings",
         "legal planning", "disability insurance"}
T_FORA = re.compile(r"non-?us\b|nonresident alien|^investing (from|in) |\bUCITS\b|outside the US", re.I)
T_META = re.compile(r"\d{4} new pages|annual report|archive of current events|tax distributions$|posting images", re.I)
T_EUA = re.compile(r"\b529\b|\b40[13]\(|\b457\b|\bIRA\b|\bRoth\b|Medicare|Social Security|\bHSA\b|Individual Retirement", re.I)
usados, perdidos = collections.Counter(), collections.Counter()


def grupo(titulo, cats, vazio):
    if vazio: return "vazios"
    if T_META.search(titulo): return "meta"
    if cats & C_FORA or T_FORA.search(titulo): return "fora-dos-eua"
    if cats & C_META: return "meta"
    if cats & C_EUA or T_EUA.search(titulo): return "regras-eua"
    return "geral"


def modelo(t, titulo):
    nome = re.sub(r"\s+", " ", str(t.name)).strip().lower().replace("_", " ")
    usados[nome] += 1
    pos = [str(p.value).strip() for p in t.params if not p.showkey]
    kv = {str(p.name).strip().lower(): str(p.value).strip() for p in t.params}
    g = lambda *ks: next((kv[k] for k in ks if kv.get(k)), "")
    if nome.startswith(("pagename", "fullpagename")): return titulo
    if nome.startswith("#tag:ref"):
        return f" (nota: {nome_resto(t)})"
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
        return "\n''Ver tambem: " + ", ".join(f"[[{x}]]" for x in pos if x) + "''\n"
    if nome == "for": return f"\n''Para {pos[0]}, ver [[{pos[1]}]].''\n" if len(pos) > 1 else ""
    if nome in ("blockquote", "quotation", "quote", "cquote"):
        return f"\n<blockquote>\n{g('quote', 'text', '1')}\n</blockquote>\n"
    if nome in ("notice", "warning", "note", "tip", "caution", "important"):
        return f"\n'''Aviso ({nome}):''' {g('1', 'text')}\n"
    if nome == "content removed": return "\n'''Conteudo removido pela wiki:''' " + " ".join(pos) + "\n"
    if nome in ("isin", "mf", "vf", "mstarfundlink", "etf", "ticker"): return pos[0] if pos else ""
    if nome == "sfn": return " (" + ", ".join(pos) + (f", p. {g('p')}" if g("p") else "") + ")"
    if nome in ("dead link", "broken link"): return " (link quebrado)"
    if nome == "!": return "|"
    if nome in ("nowrap", "trim", "hatnote", "tooltip", "abbr", "small", "center", "code"): return pos[0] if pos else ""
    if nome == "color": return pos[-1] if pos else ""
    if nome.startswith((":", "#widget:google", "spreadsheet")):
        return "\n''(Tabela ou planilha incorporada: nao veio na exportacao, ver a fonte.)''\n"
    if pos or len(kv) > 0: perdidos[nome] += 1
    return ""


def nome_resto(t):
    cab = str(t.name).split(":", 2)
    pos = [str(p.value).strip() for p in t.params if not p.showkey]
    return pos[0] if pos else (cab[2] if len(cab) > 2 else "")


def limpar(texto, titulo):
    cod = mw.parse(texto)
    for _ in range(8):
        ts = [t for t in cod.filter_templates() if not any(p.value.filter_templates() for p in t.params)]
        if not ts: break
        for t in ts:
            try: cod.replace(t, modelo(t, titulo))
            except ValueError: pass
        cod = mw.parse(str(cod))
    s = str(cod)
    s = re.sub(r"\[\[\s*(File|Image|Category)\s*:(?:[^\[\]]|\[\[[^\]]*\]\])*\]\]", "", s, flags=re.I)
    return re.sub(r"__(NO|FORCE)?(TOC|EDITSECTION)__", "", s)


def slug(t):
    return (re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")[:70] or "x") + "-" + hashlib.sha1(t.encode()).hexdigest()[:4]


def main(xml, saida):
    raiz = parse(xml).getroot(); ns = raiz.tag.split("}")[0] + "}"
    pags = []
    for p in raiz.iter(ns + "page"):
        tit, txt = p.findtext(ns + "title"), p.findtext(f"{ns}revision/{ns}text") or ""
        cats = {c.strip().replace("\u200f", "").replace("\u200e", "").lower()
                for c in re.findall(r"\[\[\s*Category:\s*([^\]|]+)", txt, re.I)}
        pags.append(dict(t=tit, x=txt, d=(p.findtext(f"{ns}revision/{ns}timestamp") or "")[:10], c=cats, g=grupo(tit, cats, bool(re.search(r"\{\{\s*content removed", txt, re.I)) and len(txt) < 1500), s=slug(tit)))
    onde = {p["t"].lower(): p for p in pags}

    def pandoc(w):
        return subprocess.run(["pandoc", "-f", "mediawiki", "-t", "gfm-raw_html", "--wrap=none"], input=w,
                              capture_output=True, text=True, timeout=120)

    def feito(p):
        r = pandoc(p["w"])
        if r.returncode:  # atributos de tabela malformados: tira os estilos e tenta de novo
            w = re.sub(r"<!--.*?-->", "", p["w"], flags=re.S)
            w = re.sub(r"^(\s*:*\s*\{\|).*$", r"\1", w, flags=re.M)
            w = re.sub(r"^(\s*\|-).*$", r"\1", w, flags=re.M)
            r = pandoc(w)
            if r.returncode:  # ultimo recurso: tabela vira texto simples
                r = pandoc(re.sub(r"^\s*:*\s*(\{\||\|\}|\|-|\|\+|[|!])", "\n", w, flags=re.M))
                if not r.returncode: simples.append(p["t"])
        if r.returncode: return p, None, r.stderr[:200]
        def link(m):
            alvo = re.sub(r"%([0-9A-Fa-f]{2})", lambda h: chr(int(h[1], 16)), m[1]).replace("_", " ")
            base, _, anc = alvo.partition("#")
            if not base: return m[0]
            d = onde.get(base.strip().lower())
            return f"](../{d['g']}/{d['s']}.md)" if d else f"]({WIKI}{quote(base.strip().replace(' ', '_'))})"
        return p, re.sub(r'\]\((?!https?:|//|#|mailto:)([^()\s]+(?:\([^()\s]*\)[^()\s]*)*)(?: "wikilink")?\)', link, re.sub(r"\[ +(?=\S)", "[", r.stdout)), ""

    for p in pags: p["w"] = limpar(p["x"], p["t"])
    saida = Path(saida); erros = []; simples = []; linhas = collections.defaultdict(list); tot = collections.Counter()
    with ThreadPoolExecutor(8) as ex:
        for p, md, e in ex.map(feito, pags):
            if md is None: erros.append((p["t"], e)); continue
            (saida / p["g"]).mkdir(parents=True, exist_ok=True)
            cab = {"titulo": p["t"], "fonte": WIKI + quote(p["t"].replace(" ", "_")), "revisado_em": p["d"], "licenca": "CC BY-SA 4.0",
                   "categorias": sorted(p["c"])}
            txt = "---\n" + "\n".join(f"{k}: {json.dumps(v, ensure_ascii=False)}" for k, v in cab.items()) + f"\n---\n\n# {p['t']}\n\n{md}"
            (saida / p["g"] / f"{p['s']}.md").write_text(txt, encoding="utf-8")
            tk = len(txt) // 4; tot[p["g"]] += tk
            linhas[p["g"]].append(f"- [{p['t']}]({p['g']}/{p['s']}.md) | {p['d']} | ~{tk}")
    for g, ls in linhas.items():
        (saida / f"INDICE-{g}.md").write_text(f"# {g}: {len(ls)} artigos, ~{tot[g]} tokens\n\nartigo | ultima revisao | tokens estimados\n\n" + "\n".join(sorted(ls, key=str.lower)) + "\n", encoding="utf-8")
        print(g, len(ls), tot[g])
    print("erros", len(erros), erros[:9]); print("tabela virou texto:", simples); print("modelos sem conversao", perdidos.most_common(25))


if __name__ == "__main__":
    main(*sys.argv[1:3])
