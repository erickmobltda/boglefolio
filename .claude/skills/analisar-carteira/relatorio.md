# Modelo do relatório

## Regras de escrita

- Frases curtas, sem jargão. Termo técnico vem explicado em meia frase na primeira vez.
- **Reais, não só porcentagem.** "Custa R$ 1.840 por ano", não "taxa de 1,8%".
- Todo número vem do script ou da base. Diga a hipótese quando houver uma.
- **No máximo 5 mudanças.** Se houver mais, as outras entram numa linha: "depois, sem pressa".
- Ordene pelo dano: risco de ruína primeiro (dívida, reserva, limite do FGC, herança nos EUA), custo depois, elegância por último.
- Cite o arquivo da base em cada ponto, e a norma onde há imposto ou lei. Interpretação e item em aberto aparecem com esse nome.
- Sem nota de 0 a 10: dá precisão que não existe.
- Bloco vazio sai do relatório. Não escreva "nada a declarar".
- **Nada fora?** O veredito diz "não mexa", "O que não está" vira "Pontos de atenção" (se houver) e "O que fazer" traz só o próximo aporte. Não crie tarefa para preencher espaço.
- Critério que não deu para avaliar vai em "O que não sei", com o dado que falta.

## Estrutura

```markdown
# Análise da carteira — DD/MM/AAAA

**Veredito:** uma frase. Está no caminho? Qual é a coisa mais importante a fazer?

| | |
|---|---|
| Patrimônio | R$ … (longo prazo R$ …, reserva R$ …, outros objetivos R$ …) |
| Ações hoje / meta | …% / …% |
| Custo por ano | R$ … |
| A meta fecha? | cobre …% no cenário central (hipótese de …% ao ano acima da inflação) |

## O que está de acordo
- Ponto, e por que é bom manter. Diga também o que a pessoa fez certo.

## O que não está
| O quê | Por que importa | Tamanho | Base |
|---|---|---|---|

## O que fazer, em ordem
### 1. Ação, com valor e produto de destino
- **Por quê:**
- **Quanto custa agora:** imposto e taxas em reais. Se for zero, diga zero.
- **Quanto rende ou evita:**
- **Quando:** já, no próximo aporte, no vencimento de DD/MM/AAAA
- **O que me faria mudar de ideia:**

## O que não mexer
- Ativo, e por que ficar é melhor do que vender, mesmo não sendo o ideal.

## Próximo aporte
Divisão de R$ … e em quantos meses a carteira volta para a faixa.

## A meta
Os três cenários do script e o que mais pesa: aporte, prazo, gasto ou o benefício do INSS.

**Por que esta alocação:** a sugerida, uma mais conservadora e uma mais arrojada, com a perda em reais de cada uma (comando `queda`).

## O que não sei
- Hipóteses usadas, dados que faltaram, regras em aberto. Para cada uma, o que mudaria na recomendação.

## Seu plano, em uma página
O modelo de IPS de brasil/carteiras-modelo.md, preenchido.

---
Dados de DD/MM/AAAA, dólar a R$ …. Regras verificadas em … (brasil/regras-2027.md). Isto não é consultoria registrada na CVM.
```

## Se já houve uma análise antes

Comece por: o que foi combinado, o que foi feito, o que mudou. Não reabra decisão tomada sem fato novo.

## Decisão pontual

Use só: resposta em uma frase, a conta, o que faria mudar de ideia, a base. Cabe numa tela.
