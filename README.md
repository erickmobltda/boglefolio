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

### 1. Monte o arquivo `perfil/carteira.csv`

É uma lista do que você **tem hoje**, uma linha por investimento. Não é o histórico de compras e vendas.

O menor arquivo que funciona tem quatro colunas:

```csv
ativo;tipo;valor;onde
Tesouro Selic 2029;tesouro_selic;30.000,00;NuInvest
VWRA11;etf;85.400,00;XP
CDB Banco X 110% do CDI;cdb;50.000,00;XP
```

| Coluna | O que pôr |
|---|---|
| `ativo` | Nome ou código |
| `tipo` | `tesouro_selic`, `tesouro_ipca`, `cdb`, `lci_lca`, `etf`, `acao`, `fii`, `pgbl`, `conta`... A lista completa está no modelo |
| `valor` | Quanto vale **hoje**, no total, não por cota |
| `onde` | Banco ou corretora |

As outras colunas são opcionais, e cada uma permite uma conta a mais. As que mais ajudam:

```csv
ativo;tipo;valor;onde;moeda;custo;cambio_compra;taxa_adm;emissor;vencimento;objetivo
Tesouro Selic 2029;tesouro_selic;30.000,00;NuInvest;;27.500,00;;;;01/03/2029;reserva
CDB 110% do CDI;cdb;50.000,00;XP;;45.000,00;;;Banco X;10/05/2028;
VOO;etf;12.000,00;Avenue;USD;9.500,00;5,05;0,03;;;aposentadoria
```

| Coluna | Para quê |
|---|---|
| `custo` | Imposto se vender. É o total pago, na moeda da linha |
| `moeda` e `cambio_compra` | Investimento em dólar: `USD` e o dólar do dia da compra |
| `taxa_adm` | Quanto os fundos custam por ano |
| `emissor` e `vencimento` | Limite do FGC, por banco |
| `objetivo` | `reserva`, `aposentadoria` ou um seu, como `casa 2029`. Vazio conta como longo prazo |

Três jeitos de criar o arquivo:

- **À mão:** copie `perfil/modelo-carteira.csv` para `perfil/carteira.csv` e preencha no Excel ou no Google Planilhas. O modelo explica todas as colunas.
- **Com um extrato:** baixe a posição da sua corretora e peça ao Claude: *"converta este extrato para perfil/carteira.csv"*, com o caminho do arquivo.
- **Sem arquivo:** rode a skill e conte o que você tem. Ela monta o arquivo.

Exemplos completos: [`exemplos/ana`](exemplos/ana/carteira.csv) e [`exemplos/bruno`](exemplos/bruno/carteira.csv).

### 2. Chame a skill

Abra o Claude Code nesta pasta e digite um destes:

| Comando | O que faz |
|---|---|
| `/analisar-carteira` | Análise completa de `perfil/carteira.csv` |
| `/analisar-carteira tenho R$ 10 mil, onde aporto?` | Responde só à pergunta |
| `/analisar-carteira vale a pena vender o fundo X?` | Idem, com o imposto na conta |
| `/analisar-carteira não invisto nada ainda, por onde começo?` | Monta um plano do zero |
| `/analisar-carteira exemplos/bruno/carteira.csv` | Teste com uma pessoa fictícia |

Pedir com suas palavras, como *"analise minha carteira"*, também funciona.

### 3. Responda e confirme

Ela pergunta sobre objetivo, orçamento, imposto e risco. "Não sei" vale. Depois sugere uma alocação e espera você confirmar. Só então monta a análise.

### 4. Leia a página e decida

A análise abre no navegador, como uma página interativa:

- **O que mudar e por quê**, com o princípio Bogleheads por trás de cada mudança, o custo e o prazo
- **Ativo por ativo**, hoje e depois
- **Linha do tempo**, de hoje até o objetivo: mexa no aporte, no gasto, na idade de parar e no retorno, ou veja o que acontece se a bolsa cair
- **Rebalancear**: uma calculadora diz se está na faixa e para onde vai o próximo aporte

Marque **Adoto**, **Tenho dúvida** ou **Não adoto** em cada mudança, toque em **Copiar minhas decisões** e cole na conversa. Ou escreva *"quero decidir"*. Só o que você adotar é gravado no seu perfil.

A página fica em `perfil/analises/`, só no seu computador, e funciona sem internet. Para ver um exemplo com uma pessoa fictícia:

```bash
python3 ferramentas/pagina.py exemplos/bruno/analise.json --abrir
```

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
| `ferramentas/` | Contas da carteira, página da análise, conversão, geração do pacote e verificação |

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
