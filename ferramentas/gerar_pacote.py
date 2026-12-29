#!/usr/bin/env python3
"""Gera pacote-claude-ai/: a base em poucos arquivos .txt para subir num Projeto do claude.ai.

  python3 ferramentas/gerar_pacote.py
"""
import re
from pathlib import Path

R = Path(__file__).resolve().parent.parent
SAIDA = R / "pacote-claude-ai"
NUCLEO = """filosofia/bogleheads-investment-philosophy filosofia/investment-policy-statement filosofia/emergency-fund
filosofia/prioritizing-investments filosofia/paying-down-loans-versus-investing filosofia/managing-a-windfall filosofia/human-capital
alocacao/asset-allocation alocacao/risk-tolerance alocacao/diversification alocacao/three-fund-portfolio alocacao/two-fund-portfolio
alocacao/rebalancing alocacao/lump-sum-investing alocacao/dollar-cost-averaging alocacao/matching-strategy
fundos-e-etfs/index-fund fundos-e-etfs/expense-ratios fundos-e-etfs/cost-matters-hypothesis fundos-e-etfs/etfs-for-bogleheads
renda-fixa/bond-basics renda-fixa/treasury-inflation-protected-security renda-fixa/individual-bonds-vs-a-bond-fund
aposentadoria/safe-withdrawal-rates aposentadoria/variable-percentage-withdrawal aposentadoria/withdrawal-methods
comportamento/behavioral-pitfalls comportamento/market-timing alternativos/gold alternativos/real-estate-investment-trust""".split()


def campo(cab, nome):
    m = re.search(rf'^{nome}:\s*"?(.*?)"?\s*$', cab, re.M)
    return m[1].replace('\\"', '"') if m else ""


def artigo(p):
    cab, _, corpo = p.read_text(encoding="utf-8").partition("\n---\n")
    corpo = re.sub(r"^\[\^\d+\]:.*(?:\n    .*|\n(?=\n    ))*", "", corpo, flags=re.M)      # notas de rodape
    corpo = re.sub(r"\[\^\d+\]", "", corpo)
    corpo = re.sub(r"\[((?:[^\[\]]|\\[\[\]])*)\]\((?!https?:)[^)\s]*\)", r"\1", corpo)       # links internos
    corpo = re.sub(r"\n{3,}", "\n\n", corpo).strip()
    if p.parts[-2] == "brasil":
        linha = f"arquivo: {p.name} | verificado em {campo(cab, 'verificado_em')} | revisar em {campo(cab, 'revisar_em')}"
    else:
        linha = f"arquivo: {p.relative_to(R).as_posix()} | uso no Brasil: {campo(cab, 'uso_no_brasil')} | fonte: {campo(cab, 'fonte')}"
    return f"{'=' * 80}\n{linha}\n{'=' * 80}\n\n{corpo}\n"


def junta(titulo, arquivos):
    return f"{titulo}\n\n" + "\n\n".join(map(artigo, arquivos))


def montar():
    licenca = "Artigos da wiki Bogleheads, CC BY-SA 4.0, colaboradores da wiki. Notas de rodape retiradas para compactar."
    ordem = re.findall(r"\]\(([\w-]+\.md)\)", (R / "brasil/INDICE.md").read_text(encoding="utf-8"))
    regras = (R / "AGENTS.md").read_text(encoding="utf-8").split("## Manutenção da base")[0].strip()
    instr = ("COLE ESTE TEXTO NAS INSTRUCOES DO PROJETO NO CLAUDE.AI\n\n"
             "Neste projeto a base esta em arquivos .txt: brasil/ = 1-brasil.txt; wiki/nao-americanos/ = 2-nao-americanos.txt; "
             "wiki/ = 3-nucleo-da-filosofia.txt e os arquivos wiki-*.txt, se tiverem sido enviados. arquivo/ nao faz parte do pacote. "
             "O perfil da pessoa fica em meu-perfil, se ela tiver enviado; se nao, pergunte na conversa. "
             "A skill analisar-carteira e as ferramentas nao fazem parte deste pacote: siga o resumo abaixo e mostre as contas.\n\n" + regras + "\n")
    out = {"0-instrucoes-do-projeto.txt": instr,
           "1-brasil.txt": junta("BASE BRASIL (fonte principal)", [R / "brasil" / n for n in ordem]),
           "2-nao-americanos.txt": junta("WIKI: INVESTIDOR FORA DOS EUA\n" + licenca, sorted(x for x in (R / "wiki/nao-americanos").glob("*.md") if x.name != "INDICE.md")),
           "3-nucleo-da-filosofia.txt": junta("WIKI: NUCLEO DA FILOSOFIA\n" + licenca, [R / "wiki" / f"{n}.md" for n in NUCLEO])}
    for pasta in sorted((R / "wiki").iterdir()):
        if not pasta.is_dir() or pasta.name == "nao-americanos": continue
        arqs = [x for x in sorted(pasta.glob("*.md")) if x.name != "INDICE.md" and f"{pasta.name}/{x.stem}" not in NUCLEO
                and 'uso_no_brasil: "nao"' not in x.read_text(encoding="utf-8")[:900]]
        out[f"wiki-{pasta.name}.txt"] = junta(f"WIKI: {pasta.name.upper()} (fora os artigos do nucleo)\n" + licenca, arqs)
    return out


if __name__ == "__main__":
    SAIDA.mkdir(exist_ok=True)
    novo = montar()
    for velho in SAIDA.glob("*.txt"):
        if velho.name not in novo: velho.unlink()
    for nome, texto in novo.items():
        (SAIDA / nome).write_text(texto, encoding="utf-8")
        print(f"{len(texto) // 4:>8} tokens (aprox.)  {nome}")
