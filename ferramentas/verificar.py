#!/usr/bin/env python3
"""Confere a base inteira. Sai com codigo 1 se houver erro.

  python3 ferramentas/verificar.py
"""
import collections, datetime, re, sys
from pathlib import Path

import gerar_pacote

R = Path(__file__).resolve().parent.parent
CAMPOS = {"wiki": ("titulo", "fonte", "revisado_em", "licenca", "uso_no_brasil"), "arquivo": ("titulo", "fonte", "revisado_em", "licenca", "uso_no_brasil"),
          "brasil": ("titulo", "resumo", "verificado_em", "revisar_em", "fontes")}
SEM_CORPO_NA_ORIGEM = {"arquivo/regras-eua/401-k.md", "arquivo/regras-eua/403-b.md"}  # so tinham menus na wiki
erros, avisos = collections.defaultdict(list), collections.defaultdict(list)
hoje = datetime.date.today().isoformat()

for p in sorted(x for x in R.rglob("*.md") if ".git" not in x.parts):
    rel = p.relative_to(R).as_posix(); topo = rel.split("/")[0]; t = p.read_text(encoding="utf-8")
    for m in re.finditer(r"\]\((?!https?:|#|mailto:|ftp:|//)([^)#\s]+)(?:#[^)]*)?\)", t):
        if not (p.parent / m[1]).exists(): erros["link quebrado"].append(f"{rel} -> {m[1]}")
    if rel == "README.md":  # ancoras como o GitHub monta, e as imagens
        titulos = {re.sub(r"[^\w\- ]", "", x.lower()).replace(" ", "-") for x in re.findall(r"^#+ (.+?)\s*$", re.sub(r"```.*?```", "", t, flags=re.S), re.M)}
        erros["ancora quebrada"] += [m for m in re.findall(r"\]\(#([^)]+)\)", t) if m not in titulos]
        erros["imagem quebrada"] += [m for m in re.findall(r'(?:src|srcset)="([^"]+)"', t) if not (R / m).is_file()]
    if topo not in CAMPOS or p.name == "INDICE.md": continue
    cab, _, corpo = t.partition("\n---\n")
    for c in CAMPOS[topo]:
        if not re.search(rf"^{c}:\s*\S", cab, re.M): erros["cabecalho incompleto"].append(f"{rel}: {c}")
    if "[TABLE]" in corpo: erros["tabela perdida"].append(rel)
    if "\ue000" in corpo or re.search(r"\\?<ref", corpo): erros["marcacao crua"].append(rel)
    if re.search(r"^\[\^\d+\]:\s*$", corpo, re.M): erros["nota de rodape vazia"].append(rel)
    if len(re.sub(r"^(#|>).*$", "", corpo, flags=re.M).strip()) < 80 and rel not in SEM_CORPO_NA_ORIGEM: erros["artigo sem corpo"].append(rel)
    ind = p.parent / "INDICE.md"
    if not ind.exists() or f"({p.name})" not in ind.read_text(encoding="utf-8"): erros["fora do indice"].append(rel)
    if topo == "brasil":
        r = re.search(r'^revisar_em:\s*"?(\d{4}-\d{2}-\d{2})', cab, re.M)
        if r and r[1] < hoje: avisos["revisao vencida"].append(f"{rel} ({r[1]})")

for nome, texto in gerar_pacote.montar().items():
    f = gerar_pacote.SAIDA / nome
    if not f.exists() or f.read_text(encoding="utf-8") != texto: erros["pacote desatualizado (rode gerar_pacote.py)"].append(nome)

for nome, lista in avisos.items(): print(f"AVISO {nome}: {len(lista)}", *lista[:20], sep="\n  ")
for nome, lista in erros.items():
    if lista: print(f"ERRO {nome}: {len(lista)}", *lista[:20], sep="\n  ")
print("arquivos .md:", sum(1 for x in R.rglob("*.md") if ".git" not in x.parts), "| erros:", sum(map(len, erros.values())))
sys.exit(bool(erros))
