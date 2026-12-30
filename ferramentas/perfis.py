#!/usr/bin/env python3
"""De quem e a analise: uma pasta por pessoa dentro de perfil/. So move arquivos: nunca apaga nem escreve por cima.

  python3 ferramentas/perfis.py listar
  python3 ferramentas/perfis.py criar maria                      # pasta nova, com o perfil em branco
  python3 ferramentas/perfis.py guardar maria --manter-carteira  # recomeca: o que havia vai para perfil/_guardados/
  python3 ferramentas/perfis.py adotar maria                     # formato antigo: arquivos soltos em perfil/
"""
import argparse, datetime, json, re, shutil, sys
from pathlib import Path

import carteira as c

PERFIS = Path(__file__).resolve().parent.parent / "perfil"
GUARDADOS = "_guardados"
SOLTOS = {"meu-perfil.md": "perfil.md", "carteira.csv": "carteira.csv", "analises": "analises"}


def pasta(nome):
    """A pasta da pessoa. O nome vira letras minusculas sem acento, com hifen."""
    limpo = re.sub(r"[^a-z0-9]+", "-", c.simples(nome)).strip("-")
    if not limpo: raise c.Erro(f'"{nome}" nao serve de nome. Use letras, como maria')
    if limpo in SOLTOS: raise c.Erro(f'"{limpo}" e o nome de uma pasta do proprio programa. Use outro')
    if limpo.startswith("modelo"): raise c.Erro('o nome nao pode comecar com "modelo": o git publicaria a pasta')
    return PERFIS / limpo


def existente(nome):
    p = pasta(nome)
    if not p.is_dir(): raise c.Erro(f"nao ha ninguem salvo como {p.name}. Salvos: {', '.join(x['nome'] for x in listar()) or 'ninguem'}")
    return p


def situacao(p):
    """O que ja existe na pasta de uma pessoa."""
    texto = (p / "perfil.md").read_text(encoding="utf-8") if (p / "perfil.md").is_file() else ""
    feito = re.search(r"^Preenchido em:\s*(\d{4}-\d\d-\d\d)", texto, re.M)
    try: ativos = len(c.ler(p / "carteira.csv")[0])
    except (c.Erro, OSError, UnicodeError): ativos = 0
    analises = sorted((p / "analises").glob("*.json"))
    try: abertas = sum(not m.get("decisao") for m in json.loads(analises[-1].read_text(encoding="utf-8"))["mudancas"])
    except (IndexError, KeyError, ValueError): abertas = 0
    return {"nome": p.name, "perfil": feito[1] if feito else None, "ativos": ativos, "analise": analises[-1].stem if analises else None, "sem_decisao": abertas}


def listar():
    """As pessoas salvas, da mais recente para a mais antiga."""
    if not PERFIS.is_dir(): return []
    gente = [situacao(p) for p in PERFIS.iterdir() if p.is_dir() and p.name[0] not in "_." and p.name not in SOLTOS]
    return sorted(gente, key=lambda x: (x["analise"] or "", x["perfil"] or "", x["nome"]), reverse=True)


def criar(nome):
    p = pasta(nome)
    if p.exists(): raise c.Erro(f"{p.name} ja existe. Para recomecar: guardar {p.name}")
    p.mkdir(mode=0o700, parents=True)
    shutil.copyfile(PERFIS / "modelo-perfil.md", p / "perfil.md"); (p / "perfil.md").chmod(0o600)
    return p


def guardar(nome, manter_carteira=False, agora=None):
    """Move a pasta inteira para perfil/_guardados/ e cria outra, em branco. Devolve (nova, guardada)."""
    p = existente(nome)
    destino = PERFIS / GUARDADOS / f"{p.name}-{(agora or datetime.datetime.now()):%Y-%m-%d-%H%M%S}"
    if destino.exists(): raise c.Erro(f"{destino.name} ja existe. Tente de novo")
    destino.parent.mkdir(mode=0o700, exist_ok=True); p.rename(destino)
    nova = criar(p.name)
    if manter_carteira and (destino / "carteira.csv").is_file(): shutil.copy2(destino / "carteira.csv", nova / "carteira.csv")
    return nova, destino


def soltos():
    return [x for x in SOLTOS if (PERFIS / x).exists()]


def adotar(nome):
    """Poe na pasta da pessoa os arquivos soltos do formato antigo."""
    p, achados = pasta(nome), soltos()
    if not achados: raise c.Erro("nao ha arquivos soltos em perfil/")
    if p.exists(): raise c.Erro(f"{p.name} ja existe. Use outro nome")
    p.mkdir(mode=0o700)
    for x in achados: (PERFIS / x).rename(p / SOLTOS[x])
    for j in (p / "analises").glob("*.json"):  # o caminho antigo da carteira nao existe mais
        t = j.read_text(encoding="utf-8")
        j.write_text(re.sub(r'("carteira":\s*)"perfil/carteira\.csv"', r'\1"../carteira.csv"', t), encoding="utf-8")
    return p


def principal(argv=None):
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = a.add_subparsers(dest="comando", required=True); s.add_parser("listar")
    for n in ("criar", "guardar", "adotar"): s.add_parser(n).add_argument("nome")
    s.choices["guardar"].add_argument("--manter-carteira", action="store_true", help="a pasta nova comeca com o mesmo carteira.csv")
    o = a.parse_args(argv)
    if o.comando == "listar":
        c.tabela("Pessoas salvas", ("Nome", "Perfil de", "Ativos", "Ultima analise", "Mudancas sem decisao"),
                 [(x["nome"], x["perfil"] or "–", x["ativos"], x["analise"] or "–", x["sem_decisao"]) for x in listar()])
        if not listar(): print("Ninguem salvo ainda.")
        if soltos(): print(f"\nFORMATO ANTIGO: {', '.join(soltos())} soltos em perfil/. Pergunte de quem sao e rode: adotar NOME")
    elif o.comando == "guardar":
        nova, destino = guardar(o.nome, o.manter_carteira)
        print(f"Guardado: {destino.relative_to(PERFIS.parent)}\nPasta nova: {nova.relative_to(PERFIS.parent)}")
    else: print(f"Pasta: {(criar if o.comando == 'criar' else adotar)(o.nome).relative_to(PERFIS.parent)}")


if __name__ == "__main__":
    try: principal()
    except (c.Erro, OSError) as e: sys.exit(f"ERRO: {e}")
