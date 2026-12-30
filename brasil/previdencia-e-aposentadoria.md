---
titulo: "Previdência e aposentadoria no Brasil"
resumo: "INSS em 2027, quando PGBL e VGBL valem a pena, quanto acumular e quanto sacar. Explica por que a regra dos 4% não se aplica aqui."
verificado_em: "2026-12-29"
revisar_em: "2027-01-31"
fontes: ["https://exame.com/invest/minhas-financas/pgbl-voce-tem-ate-31-de-dezembro-para-reduzir-o-ir-veja-quanto-aportar-e-quando-nao-vale/", "https://www.gov.br/inss/pt-br/noticias/inss-2027-conheca-as-novas-regras-para-se-aposentar", "https://www.gov.br/inss/pt-br/direitos-e-deveres/inscricao-e-contribuicao/tabela-de-contribuicao-mensal", "https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2004/lei/l11053.htm", "https://www.planalto.gov.br/ccivil_03/leis/l9532.htm", "https://periodicos.fgv.br/rbfin/article/view/89040", "https://portaldalegislacao.presidencia.gov.br/ccivil_03/_ato2023-2026/2026/decreto/d13219.htm"]
---

# Previdência e aposentadoria no Brasil

## Os três pilares

1. **INSS:** renda vitalícia corrigida, com teto. É o seu "título" mais seguro contra viver muito.
2. **Previdência da empresa ou PGBL:** vantagem fiscal.
3. **Carteira própria:** ETFs e Tesouro.

## INSS

A tabela com todas as regras de transição está em [regras-2027.md](regras-2027.md), seção 7. Em resumo, para 2027:

- Quem começou depois de 13/11/2019: 62 anos (mulher, com 15 de contribuição) ou 65 (homem, com 20).
- **Não existe mais** aposentadoria só por tempo de contribuição para quem começou depois dessa data.
- Teto de 2026: R$ 8.475,55 por mês. O de 2027 sai em janeiro.

**Contribuições em 2026** *(as faixas de 2027 saem em janeiro)*:

| Salário | Alíquota sobre a faixa |
|---|---|
| Até R$ 1.621,00 | 7,5% |
| R$ 1.621,01 a R$ 2.902,84 | 9% |
| R$ 2.902,85 a R$ 4.354,27 | 12% |
| R$ 4.354,28 a R$ 8.475,55 | 14% |

**Como tratar no plano.** Bogle sugeria contar a renda pública futura como parte da renda fixa. Consulte a simulação no Meu INSS e **desconte essa renda do que a carteira precisa pagar**. Por prudência, para quem está a mais de 20 anos, simule também com 70% do valor: novas reformas são prováveis.

**Autônomo:** contribuir garante renda vitalícia, auxílio-doença e pensão. Pagar acima do mínimo é decisão atuarial. Compare com um Tesouro RendA+.

## PGBL ou VGBL

| | PGBL | VGBL |
|---|---|---|
| Dedução no IR | Até **12% da renda tributável** | Nenhuma |
| Imposto na saída | Sobre **tudo** | Só sobre o **rendimento** |
| Para quem | Declara no modelo completo **e** contribui para INSS ou regime próprio | Modelo simplificado, isento, ou já usou os 12% |
| Come-cotas | Não tem | Não tem |
| Herança | Fora do inventário e, por lei e pelo STF, do ITCMD | Igual |

**Em lei:** a dedução exige contribuir também para a previdência oficial (Lei 9.532, art. 11).

### Quando o PGBL vale a pena

Precisa cumprir **todos**:

1. Modelo completo na declaração. Confira se ele ganha do simplificado com `python3 ferramentas/carteira.py imposto`: quem está no simplificado e só passa para o completo por causa do PGBL economiza menos do que 27,5%.
2. Alíquota marginal de 27,5%, ou perto disso.
3. Plano com taxa de administração baixa (referência: até uns 0,5% ao ano em renda fixa) e **sem taxa de carregamento**.
4. Dinheiro parado por mais de 10 anos, para chegar aos 10% da tabela regressiva.
5. Você **investe a restituição**. Quem gasta, perde a vantagem.

Exemplo: renda tributável de R$ 200 mil. Aporte de R$ 24 mil economiza até R$ 6.600 de imposto agora. Depois de 10 anos, paga 10% na saída. Trocar 27,5% por 10%, com adiamento, é difícil de bater.

**Prazo:** só abate o que entrou no plano dentro do ano. Na prática, o último dia é o **último com expediente bancário**, e não 31/12: em 2026, foi 30/12. Várias instituições fecham antes *(secundária, Exame, 11/12/2026: Bradesco e XP Seguros em 29/12, BTG às 12h de 30/12)*. Se o dinheiro só for processado em janeiro, a dedução fica para o ano seguinte. Aporte até meados de dezembro e confirme o prazo.

Aportar mais de 12% em PGBL é erro: o excedente não deduz e ainda paga imposto sobre o principal na saída. O que passar vai para VGBL ou para a carteira.

### Tabela regressiva ou progressiva

| Tempo de cada aporte | Regressiva |
|---|---|
| Até 2 anos | 35% |
| 2 a 4 | 30% |
| 4 a 6 | 25% |
| 6 a 8 | 20% |
| 8 a 10 | 15% |
| Acima de 10 | **10%** |

**Em lei** (Lei 11.053, art. 1º, §6º, na redação da Lei 14.803/2024): a escolha pode ficar para o momento do primeiro resgate ou do benefício, e é irrevogável. Não decida na contratação.

A progressiva ganha para quem terá renda baixa na aposentadoria. Com a isenção até R$ 5 mil por mês (Lei 15.270), isso ficou mais comum. **Interpretação:** benefício mensal pequeno na progressiva pode sair com imposto zero.

### Quando o VGBL vale a pena

- Sucessão: paga direto ao beneficiário. Veja [sucessao.md](sucessao.md).
- Rebalancear sem imposto: trocar de fundo dentro da previdência não gera IR.
- Prazo acima de 10 anos em renda fixa: 10%, contra 15% do Tesouro. Essa diferença vale só uns **0,3% a 0,4% ao ano**. Um plano que cobre isso a mais que o Tesouro já anula a vantagem.

**IOF:** 5% sobre aportes acima de R$ 600 mil por ano (regra de 2026). Para 2027, **em aberto**.

### Plano ruim no banco? Portabilidade

Pode-se transferir para outra seguradora sem imposto e sem perder o tempo já contado. PGBL só vai para PGBL; VGBL só para VGBL. Taxa de 2% ao ano se resolve com um pedido.

## Quanto acumular

`Patrimônio necessário = (despesa anual − INSS e outras rendas) ÷ taxa de retirada`

Exemplo: despesa de R$ 120 mil por ano, INSS de R$ 48 mil. Faltam R$ 72 mil. Com retirada de 3,5%, são cerca de R$ 2,06 milhões em reais de hoje. Some o imposto dos resgates.

## A regra dos 4% vale no Brasil?

**Não como regra pronta.** Ela nasceu de dados dos EUA de 1926 a 1995 ([taxas de retirada](../wiki/aposentadoria/safe-withdrawal-rates.md)). O estudo mais direto para o Brasil é Pereira e Perlin (Brazilian Review of Finance, 2023), com 5 mil simulações corrigidas pela inflação:

| Carteira | 10 anos | 20 anos | 25 anos | 30 anos |
|---|---|---|---|---|
| 100% renda fixa (Selic e IPCA+) | 10% | 5% | 5% | **5%** |
| 75% renda fixa, 25% Ibovespa | 8% | 3% | 3% | **2%** |
| 50% renda fixa, 50% S&P 500 em reais | 7% | 3% | 3% | **2%** |
| 50% renda fixa, 50% Ibovespa | 5% | – | – | **1%** |
| Um terço em cada | 6% | – | 2% | **2%** |

O resultado é o **inverso** do americano: mais ações, menos retirada segura.

**Por que os números são tão baixos.** O estudo só chama de sustentável a taxa que sobrevive em **todas** as simulações. O americano aceita cerca de 5% de fracasso: é daí que saem os 4%. O estudo também **não desconta impostos nem taxas**, o que puxa o resultado real para baixo.

**Não conclua que basta ficar 100% em Selic.** Os próprios autores chamam o juro brasileiro de anomalia que pode diminuir. O modelo parte de um período de juro muito alto, e uma simulação não cobre calote, confisco ou inflação fora de controle, que já aconteceram aqui.

**Uso prático desta base** (julgamento, não consenso):
- Horizonte de cerca de 30 anos: planeje com **3% a 3,5%**. Fica acima dos 2% do estudo porque aceita uma chance pequena de precisar cortar gastos, supõe um piso garantido (abaixo) e saques ajustáveis. Quem não pode cortar nada deve usar 2% a 3%.
- Horizonte de 40 anos ou mais: **até 3%**.
- Monte um **piso** com INSS mais Tesouro IPCA+ ou RendA+ para as despesas essenciais. Com 7% de juro real no fim de 2026, travar parte do piso ficou barato.
- Mantenha ações globais para o crescimento e para o risco Brasil.
- Ajuste o saque à carteira em vez de seguir número fixo.

## Como sacar

**Opção simples: percentual variável (VPW).** A cada ano, multiplica-se o saldo por um percentual que cresce com a idade. Não quebra a carteira, mas a renda oscila. A tabela em [variable percentage withdrawal](../wiki/aposentadoria/variable-percentage-withdrawal.md) usa premissas de retorno globais. Serve como referência, com o INSS como base.

**Ordem dos saques** (ponto de partida):
1. O que vence e o que a carteira distribui.
2. Renda fixa ou ações, a que estiver **acima** da meta. O saque vira rebalanceamento.
3. Ações avulsas: até R$ 20 mil por mês sem imposto.
4. Previdência com mais de 10 anos: deixe por último se quiser usá-la na sucessão.

**Risco dos primeiros anos.** Uma queda grande logo no início machuca mais do que no fim. Três a cinco anos de despesas em Selic e IPCA+ curto evitam vender ações na baixa.

**Renda vitalícia de seguradora:** as tábuas e taxas oferecidas costumam ser ruins, e a conversão é irreversível. Peça a cotação e compare com o Tesouro RendA+, que paga por 20 anos.

## Aposentadoria antecipada

Quem para aos 45 não tem INSS até os 62 ou 65 e precisa de horizonte de 45 anos ou mais. Use até 3%, continue contribuindo ao INSS como facultativo se fizer sentido, e some plano de saúde, que sobe acima da inflação. Conceito: [early retirement](../wiki/aposentadoria/early-retirement.md).
