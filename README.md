# Base Bogleheads para quem mora no Brasil

Base de conhecimento para um agente de IA ensinar, tirar dúvidas e dar sugestões sobre a filosofia Bogleheads, com regras brasileiras válidas para 2027.

Não é recomendação de investimento, nem substitui contador ou advogado.

## Como usar

| Onde | Como |
|---|---|
| **Claude Code** | Abra nesta pasta e pergunte. O `CLAUDE.md` carrega as instruções sozinho |
| **Projeto no claude.ai** | Cole `pacote-claude-ai/0-instrucoes-do-projeto.txt` nas instruções do projeto e envie `1-brasil.txt`, `2-nao-americanos.txt` e `3-nucleo-da-filosofia.txt`. Os `wiki-*.txt` são opcionais, para planos pagos |
| **Outro agente** | Aponte para `AGENTS.md` |

## Analisar a sua carteira (Claude Code)

1. Copie `perfil/modelo-carteira.csv` para `perfil/carteira.csv` e preencha uma linha por investimento. Só quatro colunas são obrigatórias: `ativo`, `tipo`, `valor` e `onde`. O arquivo explica as outras.
2. Abra o Claude Code nesta pasta e digite `/analisar-carteira`.
3. Responda às perguntas sobre objetivo, orçamento, imposto e risco. "Não sei" vale.
4. Confirme a alocação sugerida e receba a análise: o que está de acordo com a filosofia, o que não está, o que mudar, quanto custa e por quê.

Sem CSV também funciona: conte o que você tem, aponte um extrato, ou comece do zero. Serve ainda para uma pergunta só: `/analisar-carteira tenho R$ 10 mil, onde aporto?`

Para testar sem dados seus: `/analisar-carteira exemplos/bruno/carteira.csv`.

**Privacidade.** Carteira, perfil e análises ficam em `perfil/`, que o git ignora. O conteúdo é lido pelo modelo de IA que você usa, como tudo o que se escreve na conversa. Não escreva CPF, senha nem número de conta. A ferramenta não acessa corretora e não executa ordens.

## Perguntas para começar

- Por onde começo? Tenho R$ 1.000 por mês.
- LCA comprada em fevereiro de 2027 paga imposto?
- VT ou VWRA para quem mora no Brasil?
- Quanto preciso juntar para me aposentar com R$ 10 mil por mês?

## O que há aqui

| Pasta | Conteúdo |
|---|---|
| `brasil/` | Guias em português: impostos de 2027, renda fixa, ETFs, exterior, previdência, carteiras, sucessão. **Fonte principal** |
| `wiki/` | 341 artigos da wiki Bogleheads, em inglês, por tema |
| `arquivo/` | Regras dos EUA, outros países, biografias e textos vencidos |
| `perfil/` | Modelos de perfil e de carteira. Os seus ficam aqui, fora do git |
| `.claude/skills/analisar-carteira/` | O roteiro da análise: entrevista, critérios e relatório |
| `exemplos/` | Duas pessoas fictícias, com perfil e carteira |
| `pacote-claude-ai/` | A base em poucos arquivos, gerada por script |
| `ferramentas/` | Contas da carteira, conversão, geração do pacote e verificação |

## Manter em dia

Cada guia de `brasil/` traz `verificado_em` e `revisar_em`. Quando a data passar, peça ao agente: *"revise os arquivos vencidos nas fontes oficiais"*.

O que já tem data para mudar: teto do INSS (janeiro de 2027) e regras da declaração (março de 2027). A lista completa do que falta sair está no fim de `brasil/regras-2027.md`.

```bash
python3 ferramentas/gerar_pacote.py   # depois de editar brasil/ ou AGENTS.md
python3 ferramentas/verificar.py      # tem de terminar com zero erros
python3 ferramentas/teste_carteira.py # testes das contas
```

Para reconverter a wiki a partir de um export novo (Special:Export), veja o topo de `ferramentas/converter_xml.py`. Ele apaga e recria `wiki/` e `arquivo/`; não edite essas pastas à mão. A pasta de cada artigo é decidida em `ferramentas/classificacao.tsv`.

## Licença e origem

Os artigos de `wiki/` e `arquivo/` vêm de https://www.bogleheads.org/wiki/, exportados em 29/12/2026, sob **CC BY-SA 4.0** (https://creativecommons.org/licenses/by-sa/4.0/), autoria dos colaboradores da wiki. O endereço original está no cabeçalho de cada um.

Alterações feitas: conversão para Markdown, tabelas simplificadas, imagens e modelos da wiki retirados, aviso de uso no Brasil, reorganização em pastas. Foram excluídos 242 artigos que a wiki já havia esvaziado e 29 páginas administrativas. Ficou de fora "ChatGPT in the Bogleheads forum", com erro de formatação na origem.

Os textos de `brasil/` são originais e derivam em parte da wiki; seguem a mesma licença.
