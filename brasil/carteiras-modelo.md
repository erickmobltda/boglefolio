---
titulo: "Carteiras-modelo para quem mora no Brasil"
resumo: "Como decidir quanto em ações, quanto no Brasil, quais fundos usar, e como aportar e rebalancear pagando pouco imposto. Inclui modelo de plano escrito."
verificado_em: "2026-12-30"
revisar_em: "2027-06-30"
fontes: ["https://www.bogleheads.org/wiki/Asset_allocation", "https://www.bogleheads.org/wiki/Simple_non-US_portfolios", "https://www.bogleheads.org/wiki/Stock_asset_allocation_for_non-US_investors", "https://www.bogleheads.org/wiki/Rebalancing", "https://www.bogleheads.org/wiki/Paying_a_tax_cost_to_switch_funds", "https://www.bogleheads.org/wiki/Comparing_investments", "https://www.bogleheads.org/wiki/Value_tilting_-_stock", "https://www.bogleheads.org/wiki/Variations_on_Bogleheads_investing", "https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2004/lei/l11033.htm"]
---

# Carteiras-modelo para quem mora no Brasil

São **pontos de partida para conversa**, não recomendação pessoal. Antes de sugerir uma, o agente precisa do perfil da pessoa, em `perfil/<nome>/perfil.md`.

## Passo 1: quanto em ações

É a decisão que mais pesa. Três perguntas:

- **Capacidade:** quando precisa do dinheiro? A renda é estável? Há reserva?
- **Disposição:** em 2008 várias bolsas caíram 50%. Com 60% em ações, R$ 200 mil virariam R$ 140 mil. Você venderia?
- **Necessidade:** precisa do retorno das ações para chegar à meta? Com juro real de 7%, muitos precisam de menos risco do que imaginam.

**Vale a menor das três.** Veja [tolerância a risco](../wiki/alocacao/risk-tolerance.md).

Referências clássicas, só para começar a conversa:

| Regra | Aos 30 | Aos 45 | Aos 60 |
|---|---|---|---|
| Bogle: "idade em renda fixa" | 70% ações | 55% | 40% |
| Graham: nunca menos de 25% nem mais de 75% em ações | 25% a 75% | 25% a 75% | 25% a 75% |

**Ajuste para o Brasil** (julgamento desta base): o juro real alto e o risco local justificam menos ações do que os modelos americanos. Quem nunca passou por uma queda grande deve começar com 50% ou menos e subir depois.

| Queda das ações | 30% em ações | 50% em ações | 70% em ações |
|---|---|---|---|
| −30% | −9% | −15% | −21% |
| −50% | −15% | −25% | −35% |

*(Renda fixa parada. IPCA+ longo também pode cair junto.)*

## Passo 2: quanto das ações no Brasil

| Posição | Argumento |
|---|---|
| 0% além do que já vem no fundo global | O Brasil é menos de 1% do mercado mundial. Seu salário, imóvel e renda fixa já dependem do país |
| 10% a 30% das ações | Despesas em reais, sem retenção de imposto estrangeiro, ETF de Ibovespa a 0,03% |
| Acima de 30% | Difícil de defender: poucas empresas, concentradas em petróleo, minério e bancos |

A wiki registra estudos a favor de alguma inclinação para casa e outros a favor do peso de mercado: [ações para não americanos](../wiki/nao-americanos/stock-asset-allocation-for-non-us-investors.md). **Padrão mais simples: 0% a 20%.** Escolha e não mude.

## Passo 3: os fundos

### Carteira de dois fundos

| Parte | B3 | Exterior |
|---|---|---|
| Ações globais | MUND11 ou VWRA11 | VWRA, FWRA ou IMID |
| Renda fixa | Tesouro IPCA+ ou ETF de IPCA+ | Continua no Brasil |

É a mais simples que funciona. **Se estiver em dúvida, é esta.**

### Carteira de três fundos

| Parte | Produto | Exemplo 60/40 |
|---|---|---|
| Ações globais | MUND11 ou VWRA11, ou VWRA no exterior | 50% |
| Ações Brasil | BBOV11 ou BOVV11 | 10% |
| Renda fixa em IPCA+ | Tesouro IPCA+ ou IMAB11 | 40% |

Equivale à [three-fund portfolio](../wiki/alocacao/three-fund-portfolio.md), com o mundo no lugar dos EUA.

### Exemplos por nível de risco

| Perfil | Ações globais | Ações Brasil | IPCA+ | Selic |
|---|---|---|---|---|
| Conservador | 20% | 5% | 45% | 30% |
| Moderado | 40% | 10% | 40% | 10% |
| Arrojado | 60% | 10% | 30% | 0% |

A **reserva de emergência fica fora** desses percentuais.

### Fatias opcionais

FII, ouro e cripto não são necessários. Se quiser, limite a soma a 10% e veja [fii-ouro-cripto.md](fii-ouro-cripto.md).

**ETF de fator** também é opcional. Ele compra só ações com uma característica em comum: empresas pequenas, ações baratas ("valor"), ações que subiram há pouco ("momentum") ou empresas de contas sólidas ("qualidade"). É apostar que esse grupo vai render mais que o mercado.

- **O que a filosofia diz:** inclinar a carteira é desvio **de propósito** do método, e a wiki não recomenda a iniciantes. Há evidência histórica a favor de valor e pequenas empresas, mas essas carteiras já perderam do mercado por dez anos ou mais ([inclinar para valor](../wiki/alocacao/value-tilting-stock.md), [variações](../wiki/filosofia/variations-on-bogleheads-investing.md)).
- **O limite de Bogle:** ele duvidava da vantagem, mas aceitava até 15% das ações: 10% em valor e 5% em pequenas empresas.
- **Momentum e qualidade:** a wiki só descreve momentum, e não achei nela recomendação para nenhum dos dois.
- **Padrão desta base** *(julgamento)*: nenhum. O fundo global já tem essas ações, no peso de mercado. Se quiser mesmo assim, fique nos 15%, escreva o motivo no plano e só entre se aguentaria dez anos atrás do índice. Retorno recente não é motivo.

## Onde colocar cada coisa

| Conta | O que pôr | Motivo |
|---|---|---|
| PGBL ou VGBL barato | Renda fixa | Sem come-cotas, 10% depois de 10 anos, rebalanceia sem imposto |
| Corretora no Brasil | Tesouro, ETF Brasil, ETF global | Simples, e com o MUND11 o custo é quase o mesmo |
| Corretora no exterior | ETF irlandês que acumula | Custo menor, imposto só na venda |

Pense na carteira como **uma só**, somando todas as contas. Veja [alocação em várias contas](../wiki/alocacao/asset-allocation-in-multiple-accounts.md).

## Aportar

1. Valor fixo, no dia do salário, sem olhar notícia.
2. Todo o aporte vai para o que está **mais abaixo da meta**.
3. Dinheiro grande de uma vez: investir tudo logo costuma render mais do que parcelar, porque o mercado sobe mais do que cai. Parcelar em até 12 meses é aceitável se evitar arrependimento. Veja [aporte único](../wiki/alocacao/lump-sum-investing.md) e [dinheiro inesperado](../wiki/filosofia/managing-a-windfall.md).

## Rebalancear

**Quando:** uma vez por ano, ou quando uma parte se afastar **5 pontos** da meta (60% virar 65%), ou 25% do próprio peso em fatias pequenas (10% virar 12,5%). Veja [rebalancing](../wiki/alocacao/rebalancing.md).

**Como, do mais barato ao mais caro:**

1. Aportes novos.
2. Juros, vencimentos e distribuições.
3. Trocar dentro da previdência: sem imposto.
4. Vender ETF ou ação com **prejuízo** acumulado para compensar.
5. Vender ações avulsas até R$ 20 mil no mês.
6. Vender o resto e pagar 15%.

Exemplo: R$ 300 mil, meta 60/40, hoje 66/34. As ações passaram R$ 18 mil. Com aportes de R$ 3 mil por mês só em renda fixa, a carteira volta para perto da meta em menos de um ano, sem vender nada.

Conta: depois de 10 meses, R$ 198 mil em ações e R$ 132 mil em renda fixa. Dá 60/40, se os preços ficarem parados.

## O que vender primeiro

Vale quando os aportes não bastam e uma parte **sobra**. A meta diz **de qual parte** sai o dinheiro. Dentro dela, a ordem é esta:

| Ordem | Sai primeiro | Por quê | Peso |
|---|---|---|---|
| 1 | O que traz risco grave: ativos dos EUA acima do limite de herança, banco acima do FGC, produto-armadilha | Um prejuízo grande pesa mais que uma taxa | Consenso |
| 2 | O que repete outro fundo da carteira | Sai sem fazer falta | Consenso |
| 3 | O que tem **menos ganho** por real vendido. Prejuízo vem antes de lucro | Paga menos imposto para tirar o mesmo valor | Consenso |
| 4 | O que cobra mais taxa | A taxa se repete todo ano | Consenso |
| 5 | **Só no empate:** o que mais perdeu da referência da mesma parte | É um desempate, não uma previsão | *(julgamento)* |

Diferença de até 10 pontos no ganho, ou de 0,05 ponto na taxa, conta como empate *(julgamento)*. Papel que só paga no vencimento fica fora da fila: leve até o fim e não renove.

**Por que o histórico vem por último.** A wiki manda tirar das partes que **subiram mais** e pôr nas que subiram menos ([rebalancing](../wiki/alocacao/rebalancing.md)). Vender o que foi pior e comprar o que foi melhor é o contrário disso. E ela avisa que rentabilidade passada não garante a futura ([comparing investments](../wiki/fundos-e-etfs/comparing-investments.md)). Por isso:

- Compare só fundos da **mesma parte**, no mesmo período, em reais e com dividendos. "Ações renderam mais que IPCA+" não muda a meta.
- Título que você leva até o vencimento não se julga pelo histórico: vale a taxa contratada.
- O que o **fundo** rendeu não é o que **você** ganhou, se comprou em várias datas.
- Um fundo de índice que ficou atrás do próprio índice todo ano tem um problema de custo. Aí a taxa já o põe na frente da fila.

**E o imposto?** Se a parte está grande demais para o seu plano, vale pagar, mesmo que a troca não "se pague" em taxa. A ideia está em [paying a tax cost to switch funds](../arquivo/regras-eua/paying-a-tax-cost-to-switch-funds.md), mas as contas de lá são dos EUA. Para trocar um fundo por outro igual e mais barato, faça a conta.

## Plano escrito (IPS)

Um plano de uma página evita decisões na emoção. Base: [investment policy statement](../wiki/filosofia/investment-policy-statement.md).

```
Meta: ter R$ ______ em reais de hoje em ______ (ano), para gastar R$ ______ por mês.
Reserva: ______ meses de despesas em ______.
Alocação: ___% ações globais, ___% ações Brasil, ___% IPCA+, ___% Selic.
Fundos: ______, ______, ______.
Aporte: R$ ______ todo dia ___.
Rebalanceio: em ______ (mês), ou se algo se afastar 5 pontos.
Não faço: comprar por notícia, trocar de fundo por rentabilidade recente, day trade.
Se a bolsa cair 40%: não vendo. Continuo aportando e releio esta página.
Só mudo o plano se: mudar de emprego, família, saúde ou prazo. Mercado não é motivo.
```

## Perguntas que derrubam uma carteira complicada

- Cada fundo faz algo que os outros não fazem?
- Você saberia explicar a carteira para quem vai cuidar dela se você faltar?
- O que muda no resultado se você cortar metade dos fundos? Em geral, nada.
