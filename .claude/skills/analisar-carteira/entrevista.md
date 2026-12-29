# Entrevista

Adaptada do [modelo que a comunidade usa para pedir análise de carteira](../../../wiki/nao-americanos/my-portfolio-seeking-advice.md).

## Como perguntar

**Toda pergunta abre na ferramenta de perguntas (`AskUserQuestion`), a mesma do plan mode.** A pessoa vê uma pergunta por vez e escolhe uma opção ou digita a resposta. **Nunca mande uma lista de perguntas em texto**, nem para números.

- **Janelas de até 4 perguntas**, na ordem abaixo. Uma coisa por pergunta: "idade e prazo" são duas.
- **Pule** o que o perfil, o CSV ou o pedido já responderam. Perfil com mais de um ano: mostre o resumo e pergunte só o que mudou.
- **Pergunta que depende de outra** (a linha "Se sim") vai na janela seguinte, junto com as próximas.
- **Números:** dê faixas plausíveis **para esta pessoa** e termine a pergunta com "Escolha uma faixa ou digite o valor". Se ela escolher a faixa, use o lado prudente: gasto e dívida pelo topo; renda, aporte e reserva pelo piso; idade pelo meio. Anote a faixa no perfil. Dívida cara pede o valor exato.
- **Não crie a opção "Outro":** a janela já tem o campo para digitar. "Não sei" entra como opção quando for provável.
- **A pergunta se explica sozinha:** a janela pode esconder o texto de antes. Cite o ativo e o valor, e diga em meia frase por que pergunta, quando não for óbvio.
- Marque várias opções (`multiSelect`) onde a tabela diz *(várias)*.
- "Não sei" e "prefiro não dizer" valem. Use a hipótese da tabela, avise e anote.
- Resposta que não fecha (gasta mais do que ganha, quer se aposentar em 3 anos sem patrimônio) se devolve com a conta, sem julgamento, em outra janela.
- Decisão pontual: só as linhas com ● e as que mudam aquela resposta.

Antes da primeira janela, uma linha: quantas janelas serão, e que não é para mandar CPF, senha nem número de conta. Entre as janelas, nada de texto longo.

**Agente sem essa ferramenta:** faça uma pergunta por mensagem e espere a resposta.

## Janela 1: para que é o dinheiro

| Pergunta | Opções | Muda o quê | Se não souber |
|---|---|---|---|
| ● Quantos anos você tem? | Faixas de 10 anos | Prazo | Não siga sem isso |
| ● Para que é este dinheiro? | Aposentadoria · Comprar algo com data · Viver de renda já · Ainda não sei | Quanto pode ir para ações | Aposentadoria |
| Com que idade quer parar de trabalhar? | Faixas a partir da idade dela · Já parei | Prazo, taxa de retirada | 65 |
| Quanto quer gastar por mês depois, em reais de hoje? | Faixas | Patrimônio necessário | 80% do gasto atual |

● Se for comprar algo com data: quanto custa, e em que ano?

## Janela 2: família e o que falta no arquivo

| Pergunta | Opções | Muda o quê | Se não souber |
|---|---|---|---|
| Tem outro objetivo com data? *(várias)* | Nenhum · Casa · Faculdade · Carro ou viagem | O que fica fora das ações | Nenhum |
| Quem depende da sua renda? *(várias)* | Ninguém · Filhos · Cônjuge · Pais ou outros | Reserva, seguro, sucessão | Ninguém |
| ● O que falta no arquivo? *(várias)* | Nada · Conta ou reserva · Previdência ou FGTS · Cripto, conta fora ou imóvel | Análise de metade do patrimônio engana | Diga que pode faltar |
| Para que serve o ativo X, de R$ Y? | Reserva · Longo prazo · Esperando para investir | Classe do ativo | Longo prazo |

A última só existe se algum ativo tiver função duvidosa, como fundo de caixa em dólar.

- Se há objetivo: valor e ano de cada um.
- Se há dependentes: tem seguro de vida? Os beneficiários da previdência estão em dia? Sem resposta, trate como "não tem".
- Se falta algo: quanto há em cada item marcado.

## Janela 3: o dinheiro do mês

| Pergunta | Opções | Muda o quê | Se não souber |
|---|---|---|---|
| Quanto você gasta por mês? | Faixas | Reserva e meta | Renda menos o que sobra |
| Quanto recebe por mês, já líquido? | Faixas | Capacidade de investir | Gasto mais aporte |
| De onde vem a renda? | CLT · Servidor · Autônomo · Empresa própria | Tamanho da reserva, capacidade de risco | Trate como instável |
| Quanto investe por mês, **fora** a previdência descontada na folha? | Faixas | Aporte, prazo para corrigir | O que sobrou nos últimos 3 meses |

## Janela 4: reserva e dívidas

| Pergunta | Opções | Muda o quê | Se não souber |
|---|---|---|---|
| ● Quanto tem de reserva de emergência? | Não tenho · Faixas em meses de gasto | Vem antes da carteira | Não tem |
| ● Quais dívidas você tem? *(várias)* | Nenhuma · Cartão ou cheque especial · Consignado ou pessoal · Financiamento | Vem antes de investir | Pergunte uma a uma |

- Se tem reserva: onde está?
- Para **cada** dívida: quanto custa **quitar hoje**? Quais os juros? Qual a parcela?
- Se há dívida: o gasto por mês que você disse já inclui as parcelas?
- Financiamento com TR: quanto a TR somou nos últimos 12 meses? Se não souber, pesquise.

## Janela 5: imposto e previdência

| Pergunta | Opções | Muda o quê | Se não souber |
|---|---|---|---|
| Qual modelo de declaração do IR você usa? | Completa · Simplificada · Não declaro · Não sei | PGBL ou VGBL | Simplificada: não sugira PGBL |
| Contribui ao INSS? | Sobre o teto · Sobre um salário mínimo · Regime próprio · Não contribuo | Quanto a carteira precisa pagar | Um salário mínimo (valor em `brasil/regras-2027.md`) |
| A empresa oferece previdência e deposita junto com você? | Sim, uso toda · Sim, não uso toda · Não oferece · Não sei | Prioridade 2 | Peça para conferir no RH |
| Tem cidadania americana, green card ou residência fiscal fora? | Não · Cidadania ou green card · Residência fiscal fora | Muda quase tudo: a base não cobre | Não tem |

- Se completa: qual a alíquota mais alta?
- Se simplificada, com dependentes ou previdência: já comparou os dois modelos?
- Se contribui: quanto a simulação do Meu INSS promete? **A partir de que idade?** Já inclui o fundo de pensão?
- Só se houver venda ou herança em jogo: em que estado mora (ITCMD)? Quanto valia o dólar em cada compra lá fora (sem resposta, mostre a conta com dois câmbios)? Tem prejuízo de bolsa a compensar?

**Servidor com regime próprio:** a base só cobre o INSS. Use o valor e a idade que a pessoa trouxer do órgão, diga que não conferiu a regra e mande confirmar lá.

## Janela 6: risco

| Pergunta | Opções | Muda o quê | Se não souber |
|---|---|---|---|
| ● Qual a maior perda que aguentaria **sem vender**? | As quatro abaixo | Teto de ações | −20% |
| Já passou por uma queda grande com dinheiro seu? O que **fez**? | Não mexi · Comprei mais · Vendi · Nunca passei | O que fez vale mais do que o que diz que faria | Nunca passou: teto de 50% em ações |
| Tem ou aceita ter conta fora do país? | Já tenho · Aceito abrir · Prefiro só no Brasil | ETF na B3 ou irlandês direto | B3 |
| Há algo que não quer ter ou não quer vender? | Nada · Não quero ter certo setor · Não quero vender certo ativo | Restrições | Nenhuma |

Na primeira, use o patrimônio de longo prazo **da pessoa**. Com R$ 200 mil:

> "Imagine que em um ano seus R$ 200 mil encolham, e ninguém saiba quando voltam. Qual é a **maior perda que você aguentaria sem vender** e seguindo com os aportes?"
> Até R$ 180 mil (−10%) · Até R$ 160 mil (−20%) · Até R$ 140 mil (−30%) · Até R$ 120 mil (−40%) ou menos

Não pergunte "a partir de quanto você venderia": a resposta seria o ponto de pânico, e a carteira precisa ficar **antes** dele. Se o patrimônio cresceu muito desde a última queda que a pessoa viveu, mostre a perda em reais de hoje.

## Depois

Copie `perfil/modelo-perfil.md` para `perfil/meu-perfil.md`, se ainda não existir, e preencha **a cada janela**: se a conversa cair, nada se perde. Marque como **(hipótese)** o que a pessoa não confirmou.
