<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/imagens/faixa-escuro.svg">
  <img src="docs/imagens/faixa-claro.svg" alt="Bogleheads para quem mora no Brasil. Simples, barato, por muito tempo. Regras de 2027.">
</picture>

## TL;DR

Um especialista na [filosofia Bogleheads](https://www.bogleheads.org/wiki/Getting_started) dentro do Claude Code. Ele tira dúvidas e **analisa a sua carteira** com os impostos e os produtos do Brasil: quanto ter em cada parte, quanto falta, o que vender primeiro e para onde levar o dinheiro.

1. [Baixe](#instalar) este projeto e abra o [Claude Code](https://code.claude.com/docs) na pasta dele.
2. Digite `/analisar-carteira` e responda às perguntas. Não precisa ter nada pronto.
3. Leia a página que se abre no navegador e decida uma mudança por vez.

- **Falta algum programa?** Ele confere e oferece instalar.
- **Seus arquivos** ficam na pasta `perfil/`, no seu computador. Para analisar, o Claude os lê, e isso passa pela nuvem. A declaração de IR é limpa antes, e só vai com o seu ok.
- **Ele não** acessa corretora, não compra, não vende e não pede senha.

> [!IMPORTANT]
> Isto não é recomendação de investimento, nem substitui contador ou advogado. A decisão é sua.

## Vá direto ao assunto

| Quero... | Leia |
|---|---|
| Começar | [Instalar](#instalar) · [Como funciona](#como-funciona) |
| Preparar meus dados | [A carteira](#a-carteira) · [Declaração de IR](#declaração-de-ir) |
| Analisar mais de uma pessoa, ou recomeçar | [De quem é a análise](#de-quem-é-a-análise) |
| Entender o resultado | [A página](#a-página) · [De onde vem a rentabilidade](#de-onde-vem-a-rentabilidade) |
| Saber o que acontece com meus dados | [Privacidade e backup](#privacidade-e-backup) |
| Só perguntar | [Tirar dúvidas](#tirar-dúvidas) |
| Usar sem o Claude Code | [claude.ai ou outro agente](#claudeai-ou-outro-agente) |
| Mexer na base | [O que há aqui](#o-que-há-aqui) · [Manter em dia](#manter-em-dia) · [Licença](#licença-e-origem) |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/imagens/topo-escuro.webp">
  <img src="docs/imagens/topo-claro.webp" alt="Topo da página de análise: o veredito em uma frase, um mapa com o caminho até a aposentadoria e quatro números.">
</picture>

<sub>A análise do Bruno, uma pessoa fictícia. Todas as imagens daqui são dele.</sub>

## Instalar

```bash
git clone https://github.com/erickmobltda/boglefolio.git
cd boglefolio
claude
```

Sem git? Use o botão verde **Code** e **Download ZIP**, no alto da página do GitHub.

Você precisa do [Claude Code](https://code.claude.com/docs). Do resto, a skill cuida: ela confere, diz para que serve, mostra o comando e **só instala se você concordar**.

| Programa | Para quê | Precisa? |
|---|---|---|
| Python 3.9 ou mais novo | As contas e a página | Sim |
| pdftotext, do pacote gratuito Poppler | Ler o PDF da declaração de IR | Só se você quiser usar o PDF |

<details>
<summary>Prefiro instalar eu mesmo</summary>

| Sistema | Python | pdftotext |
|---|---|---|
| Mac com [Homebrew](https://brew.sh) | `brew install python` | `brew install poppler` |
| Mac sem Homebrew | `xcode-select --install` | Precisa do Homebrew |
| Windows | `winget install 9NQ7512CXL7T -e`, depois `py install` | `winget install -e --id oschwartz10612.Poppler` |
| Ubuntu, Debian | `sudo apt install python3` | `sudo apt install poppler-utils` |

</details>

**Só o Mac foi testado de verdade.** Os comandos de Windows e Linux vêm da documentação de cada projeto.

## Como funciona

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/imagens/passos-escuro.svg">
  <img src="docs/imagens/passos-claro.svg" alt="Quatro passos: escolha de quem é, responda às perguntas, leia a página, decida cada mudança.">
</picture>

As perguntas são sobre objetivo, orçamento, dívidas, imposto e risco. "Não sei" vale, e a [declaração de IR](#declaração-de-ir) adianta várias. Antes de montar o plano, a skill confirma com você quanto vai para ações. O que você responde fica salvo, e da próxima vez a skill só pergunta o que mudou.

| Digite | O que acontece |
|---|---|
| `/analisar-carteira` | Pergunta de quem é e faz a análise completa |
| `/analisar-carteira maria` | Vai direto para a Maria |
| `/analisar-carteira tenho R$ 10 mil, onde aporto?` | Responde só à pergunta |
| `/analisar-carteira vale a pena vender o fundo X?` | Responde com o imposto na conta |
| `/analisar-carteira não invisto nada ainda, por onde começo?` | Monta um plano do zero |
| `/analisar-carteira exemplos/bruno/carteira.csv` | Teste com uma pessoa fictícia |

Pedir com suas palavras, como *"analise minha carteira"*, também funciona.

## A carteira

É a lista do que você **tem hoje**, uma linha por investimento. Não é o histórico de compras e vendas. Há três jeitos de criar:

- **Conte na conversa.** A skill monta o arquivo e mostra a tabela para você conferir.
- **Aponte um extrato** ou uma planilha da corretora. A skill converte.
- **Preencha à mão.** Copie [`perfil/modelo-carteira.csv`](perfil/modelo-carteira.csv) para `perfil/SEU-NOME/carteira.csv` e abra no Excel ou no Google Planilhas.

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
| `tipo` | `tesouro_selic`, `tesouro_ipca`, `cdb`, `lci_lca`, `etf`, `acao`, `fii`, `pgbl`, `conta`... A lista completa está no [modelo](perfil/modelo-carteira.csv) |
| `valor` | Quanto vale **hoje**, no total, não por cota |
| `onde` | Banco ou corretora |

<details>
<summary>Colunas opcionais: cada uma permite uma conta a mais</summary>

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
| `data_compra` | Rentabilidade desde a primeira compra |
| `codigo` | Código da bolsa, como `VWRA.L`, ou CNPJ **do fundo**. A skill preenche |

</details>

Exemplos completos: [Ana](exemplos/ana/carteira.csv) e [Bruno](exemplos/bruno/carteira.csv).

## De quem é a análise

Cada pessoa tem uma pasta. Dá para cuidar da sua carteira e da de alguém da família sem misturar.

```
perfil/
├── maria/
│   ├── perfil.md       as respostas e o que foi decidido
│   ├── carteira.csv    os investimentos
│   └── analises/       uma página por análise
├── joao/
└── _guardados/         o que foi trocado ao recomeçar
```

Ao começar, você escolhe com as setas: alguém já salvo ou uma pessoa nova. Para quem já está salvo:

| Opção | O que acontece |
|---|---|
| **Continuar com o que está salvo** | Só pergunta o que falta ou mudou |
| **Refazer as perguntas** | Mantém a carteira e recomeça a entrevista |
| **Tudo do zero** | Recomeça tudo |

As duas últimas **não apagam nada**: a pasta de antes vai para `_guardados/`. Para voltar, é só mover a pasta de volta.

## Declaração de IR

**Opcional.** O PDF da última declaração adianta renda, imposto, dependentes, bens e custo de compra. Também mostra se o PGBL baixa mesmo o seu imposto.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/imagens/declaracao-escuro.svg">
  <img src="docs/imagens/declaracao-claro.svg" alt="No seu computador, o pdftotext lê o PDF, o script tira os seus dados e você confere. Se não quiser usar, o texto é apagado. Se der o ok, o Claude, na nuvem, lê o texto limpo.">
</picture>

1. A skill abre a pasta `perfil/SEU-NOME/declaracao/`. Ponha ali o PDF da **declaração**, não o recibo. Você baixa em gov.br, *Meu Imposto de Renda*, na parte de cópia da declaração.
2. O **pdftotext** lê o PDF e o script [`declaracao.py`](ferramentas/declaracao.py) limpa o texto. Nenhum dos dois usa a internet.
3. O resultado se abre no seu editor de texto. Leia. Pode apagar mais coisas e salvar.
4. **Só depois do seu ok** o texto limpo vai para o Claude. Antes disso, ele recebe só a contagem: "tirei 3 CPFs, 4 nomes".
5. Cada valor aparece como opção na pergunta, para você confirmar ou corrigir. Depois, pode apagar o PDF.

| Sai | Fica |
|---|---|
| Nome, CPF, título de eleitor, recibo | Ano de nascimento, estado, tipo de ocupação |
| Endereço, telefone, e-mail | Valores e datas |
| Nome e CPF de dependentes | Quantos são e o ano de nascimento |
| Empresa onde trabalha, médicos, clínicas e escolas | Nome de bancos e de investimentos |
| Agência, conta, matrícula, placa, RENAVAM, contratos | Tipo do bem e valor em cada ano |

> [!WARNING]
> **A limpeza pode deixar passar** um nome solto na descrição de um bem. Por isso existe a sua conferência. Se o script não reconhecer o PDF, ele para e não grava nada.

A declaração **não** traz o saldo devedor nem os juros do financiamento, e mostra quanto os bens **custaram**, não quanto valem. Isso continua sendo perguntado.

## A página

Ela abre no navegador e funciona sem internet. Para ver a do Bruno:

```bash
python3 ferramentas/pagina.py exemplos/bruno/analise.json --abrir
```

**Diagnóstico.** Quanto a filosofia pede em cada parte para o seu caso, quanto você tem e quanto falta. O **?** abre o porquê.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/imagens/diagnostico-escuro.webp">
  <img src="docs/imagens/diagnostico-claro.webp" alt="Barras Hoje, Depois e Alvo, e uma tabela com quanto sobra ou falta em ações globais, IPCA+, Selic, multimercado e outros.">
</picture>

**O que vender, e em que ordem.** Primeiro o risco grave, depois o que repete outro fundo, o que paga menos imposto e o que cobra mais. A rentabilidade só desempata, e **cada porcentagem é um link para a fonte**.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/imagens/vender-escuro.webp">
  <img src="docs/imagens/vender-claro.webp" alt="Tabela de ativos em ordem de venda, com ganho embutido, rentabilidade desde a compra, referências no mesmo período, o que fazer e por quê.">
</picture>

**O que mudar e por quê.** De onde sai o dinheiro, para onde vai, quanto custa e o princípio Bogleheads por trás.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/imagens/mudanca-escuro.webp">
  <img src="docs/imagens/mudanca-claro.webp" alt="Uma mudança sugerida: trocar o VOO por um fundo irlandês, com taxa e rentabilidade dos dois lados, passo a passo, teoria e os botões Adoto, Tenho dúvida e Não adoto.">
</picture>

**Simulador.** Ligue e desligue cada mudança e compare com não mudar nada: patrimônio, risco, reserva, imposto e taxas. Mexa também no aporte, no gasto, na idade de parar e no retorno, ou veja o que acontece se a bolsa cair pela metade.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/imagens/tempo-escuro.webp">
  <img src="docs/imagens/tempo-claro.webp" alt="Simulador com uma chave por mudança, uma tabela que compara não mudar nada com o que foi marcado, e o gráfico do patrimônio dos 42 aos 60 anos.">
</picture>

**Rebalancear.** A calculadora diz se você está na faixa e para onde vai o próximo aporte.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/imagens/rebalancear-escuro.webp">
  <img src="docs/imagens/rebalancear-claro.webp" alt="Calculadora de rebalanceamento: quanto há em cada classe, a meta e o destino do próximo aporte.">
</picture>

**Para decidir:** marque **Adoto**, **Tenho dúvida** ou **Não adoto** em cada mudança, toque em **Copiar minhas decisões** e cole na conversa. Ou escreva *"quero decidir"*. Só o que você adotar entra no seu plano.

### De onde vem a rentabilidade

| Ativo | Fonte | Oficial? |
|---|---|---|
| CDI e dólar | Banco Central | Sim |
| Títulos do Tesouro | Tesouro Nacional | Sim |
| Fundos com CNPJ | CVM | Sim |
| ETFs, ações e FIIs | Yahoo Finance, com dividendos | **Não**, e a página avisa |

- O script recusa preço parado, com buraco ou velho. Aí a página diz "sem histórico confiável", em vez de inventar.
- **Ela não escolhe a sua carteira.** Serve para comparar fundos da mesma parte. Passado não prevê o futuro.
- Sem internet, a análise sai sem essa coluna.

## Privacidade e backup

| O quê | Onde fica | Vai para o git? | O Claude lê? |
|---|---|---|---|
| Carteira, respostas e análises | `perfil/<nome>/` | Não | Sim |
| PDF da declaração e texto não aprovado | `perfil/<nome>/declaracao/` | Não | Não: uma trava proíbe |
| Texto limpo que você aprovou | `perfil/<nome>/declaracao-AAAA.txt` | Não | Sim |

- **O que o Claude lê vai para a nuvem da Anthropic**, como tudo o que se escreve na conversa. Não escreva CPF, senha nem número de conta.
- **A trava** está em [`.claude/settings.json`](.claude/settings.json). Ela barra a leitura direta da pasta, inclusive por comandos como `cat`. Não é um cofre: não impede um programa qualquer de abrir o arquivo. Depois de aprovar o texto, apague o PDF.
- **Na internet**, a skill pesquisa só o nome, o código do investimento ou o CNPJ do fundo. Valores e o seu nome não vão.

**Backup:** copie a pasta `perfil/` inteira para um lugar seguro. O melhor momento é depois de decidir as mudanças. Para restaurar, ponha a pasta de volta.

## Tirar dúvidas

Não precisa de perfil nem de carteira. Abra o Claude Code nesta pasta e pergunte:

- Por onde começo? Tenho R$ 1.000 por mês.
- LCA comprada em fevereiro de 2027 paga imposto?
- VT ou VWRA para quem mora no Brasil?
- Quanto preciso juntar para me aposentar com R$ 10 mil por mês?

Prefere ler? Comece pelo [índice dos guias em português](brasil/INDICE.md).

## claude.ai ou outro agente

| Onde | Como |
|---|---|
| **Projeto no claude.ai** | Cole [`0-instrucoes-do-projeto.txt`](pacote-claude-ai/0-instrucoes-do-projeto.txt) nas instruções do projeto e envie `1-brasil.txt`, `2-nao-americanos.txt` e `3-nucleo-da-filosofia.txt`, da mesma pasta. Os `wiki-*.txt` são opcionais, para planos pagos. A análise com página não vai junto |
| **Outro agente** | Aponte para [`AGENTS.md`](AGENTS.md) |

## O que há aqui

| Pasta | Conteúdo |
|---|---|
| [`brasil/`](brasil/INDICE.md) | Guias em português: impostos de 2027, renda fixa, ETFs, exterior, previdência, carteiras, sucessão. **Fonte principal** |
| [`wiki/`](wiki/INDICE.md) | 341 artigos da wiki Bogleheads, em inglês, por tema |
| `arquivo/` | Regras dos EUA, outros países, biografias e textos vencidos |
| `perfil/` | Os modelos. Os seus dados ficam aqui, fora do git |
| [`exemplos/`](exemplos/LEIAME.md) | Duas pessoas fictícias, com perfil e carteira |
| [`.claude/skills/analisar-carteira/`](.claude/skills/analisar-carteira/SKILL.md) | O roteiro da análise: entrevista, critérios, relatório e instalação |
| `ferramentas/` | Contas, rentabilidade, página, limpeza da declaração, geração do pacote e verificação |
| `pacote-claude-ai/` | A base em poucos arquivos, gerada por script |

## Manter em dia

Cada guia de `brasil/` traz a data em que foi verificado e a data de revisar. Quando ela passar, peça: *"revise os arquivos vencidos nas fontes oficiais"*.

Já têm data para mudar: o teto do INSS (janeiro de 2027) e as regras da declaração (março de 2027). A lista completa está no fim de [`regras-2027.md`](brasil/regras-2027.md).

<details>
<summary>Comandos para quem edita a base</summary>

```bash
python3 ferramentas/gerar_pacote.py     # depois de editar brasil/ ou AGENTS.md
python3 ferramentas/verificar.py        # tem de terminar com zero erros
python3 ferramentas/teste_carteira.py   # contas
python3 ferramentas/teste_historico.py  # rentabilidade, sem usar a internet
python3 ferramentas/teste_pagina.py     # página da análise
python3 ferramentas/teste_perfis.py     # pastas por pessoa
python3 ferramentas/teste_declaracao.py # limpeza da declaração
```

Para reconverter a wiki a partir de um export novo (Special:Export), veja o topo de `ferramentas/converter_xml.py`. Ele apaga e recria `wiki/` e `arquivo/`; não edite essas pastas à mão. A pasta de cada artigo é decidida em `ferramentas/classificacao.tsv`.

</details>

## Licença e origem

Projeto independente, sem ligação com o site bogleheads.org nem com o Bogle Center.

Os artigos de `wiki/` e `arquivo/` vêm de https://www.bogleheads.org/wiki/, exportados em 29/12/2026, sob **CC BY-SA 4.0** (https://creativecommons.org/licenses/by-sa/4.0/), autoria dos colaboradores da wiki. O endereço original está no cabeçalho de cada um.

Alterações feitas: conversão para Markdown, tabelas simplificadas, imagens e modelos da wiki retirados, aviso de uso no Brasil, reorganização em pastas. Foram excluídos 242 artigos que a wiki já havia esvaziado e 29 páginas administrativas. Ficou de fora "ChatGPT in the Bogleheads forum", com erro de formatação na origem.

Os textos de `brasil/` são originais e derivam em parte da wiki; seguem a mesma licença.

A revisão de 30/12/2026 partiu de temas levantados em dois guias de u/JoaoBogle, do r/BogleheadsBrasil: o [guia geral](https://docs.google.com/document/d/1AYQPkE1IrYnVGZUHj6nTxcCnayZjL4fbetX-AS2pTVY/mobilebasic) e o [de ETFs irlandeses](https://docs.google.com/document/d/1NQHFSnYH0VzZInQzx072fNB4JpSKQEPbBPcrPjqzDXg/mobilebasic). Nenhum texto deles foi copiado. **São de 2023:** a isenção de R$ 35 mil por mês no exterior, base do guia geral, acabou em 2024.
