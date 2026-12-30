# A página da análise

O relatório é uma página que abre no navegador. Você escreve **um arquivo de dados**, e `ferramentas/pagina.py` confere, calcula e monta a página:

```bash
python3 ferramentas/pagina.py perfil/maria/analises/AAAA-MM-DD.json --abrir
```

Exemplo completo, para copiar a forma: [analise.json](../../../exemplos/bruno/analise.json). Não edite o `.html`: ele é refeito a cada vez.

## Regras de escrita

- Frases curtas, sem jargão. Termo técnico vem explicado em meia frase na primeira vez.
- **Reais, não só porcentagem.** "Custa R$ 1.840 por ano", não "taxa de 1,8%".
- Todo número vem do script ou da base. Diga a hipótese quando houver uma.
- **No máximo 6 mudanças.** Cinco bastam quase sempre. Se houver mais, as outras entram em `depois`.
- **Nomeie os ativos.** "Venda o VOO, depois o IVVB11", não "reduza ações". Siga a fila de `resumo --meta`.
- Ordene pelo dano: risco de ruína primeiro (dívida, reserva, limite do FGC, herança nos EUA), custo depois, elegância por último.
- Interpretação e item em aberto aparecem com esse nome. Cite a norma onde há imposto ou lei.
- Rentabilidade passada nunca aparece como motivo para comprar algo ou para mudar a meta. Se citar uma num texto, ponha o período.
- Sem nota de 0 a 10: dá precisão que não existe.
- **Nada fora?** `mudancas` fica vazio, e o veredito diz "não mexa". Não crie tarefa para preencher espaço.
- Critério que não deu para avaliar vai em `nao_sei`, com o dado que falta e o que mudaria.
- `**negrito**` e `*itálico*` funcionam nos textos. HTML não.

## Os campos

| Campo | O que é |
|---|---|
| `data`, `carteira`, `cambio` | AAAA-MM-DD, `"../carteira.csv"` (o caminho parte da pasta do JSON), `{"USD": 5.67}` |
| `historico` | O arquivo de `historico.py`, na mesma pasta: `"historico-AAAA-MM-DD.json"`. Sem internet, deixe de fora |
| `veredito` | O título da página: **uma frase**, até 140 letras. Está no caminho? Qual é a coisa mais importante? |
| `resumo` | Duas ou três frases. Comece pelo que a pessoa faz bem |
| `pessoa` | `nome` (como a pessoa quer ser chamada; vai no topo da página), `idade`, `idade_parar`, `gasto_hoje` (por mês, conta a reserva), `gasto_depois`, `retirada` (% ao ano), `aporte` (por mês, **como é hoje**, antes das mudanças). Se o aporte já tem data para mudar: `aporte_muda`, `[{"de": "2028-01", "por_mes": 1500, "texto": "Acaba a parcela do carro"}]`. Se houver INSS ou outra renda: `outras_rendas` e `idade_outras_rendas` |
| `meta` | A alocação que a pessoa confirmou, somando 100: `{"acoes_globais": 50, "ipca": 50}` |
| `porque_meta` | Por que essa, pelo método da seção "Alocação-alvo" de [criterios.md](criterios.md) |
| `porque_classe` | Para **cada** classe da meta e cada uma que a pessoa tem fora dela: `{"ipca": {"porque", "principio", "artigo"}}`. É o balão do **?** no diagnóstico. Diga por que essa porcentagem, para **esta** pessoa; se for 0%, por que não |
| `descida` | Opcional: `[[idade, % em ações], …]`. O primeiro ponto é a meta de hoje |
| `comprar` | Em que produto vai o aporte de cada classe da meta |
| `mudancas` | Até 6, abaixo |
| `eventos` | Opcional: `{"quando": "2028-04", "texto": "…"}`. Ponha `"mudanca": 3` se só vale com a mudança 3 ligada. Vencimentos do CSV entram sozinhos |
| `de_acordo` | `{"ponto", "porque", "principio"}`. O que a pessoa já faz certo |
| `nao_mexer` | `{"ativo", "porque"}` para **cada** ativo que fica, com o nome igual ao do CSV |
| `depois`, `nao_sei` | Listas de frases |
| `plano` | O modelo de IPS de `brasil/carteiras-modelo.md`, preenchido, uma linha por item |
| `rodape` | Data dos preços, dólar usado, regras verificadas em, e "Isto não é consultoria registrada na CVM." |

### Cada mudança

| Campo | O que é |
|---|---|
| `titulo` | A ação, com verbo: "Quitar o cartão e montar a reserva" |
| `problema` | Como está hoje, com o tamanho em reais |
| `porque` | O que acontece com **esta pessoa** se não mudar |
| `principio` | O número, de 1 a 10, na tabela de `brasil/filosofia-no-brasil.md` |
| `teoria` | O que a filosofia Bogleheads diz sobre isso, em uma ou duas frases. É a justificativa: escreva depois de ler o artigo |
| `artigo` | O arquivo lido, em `wiki/` ou `brasil/`. Prefira a wiki: a página põe o link público |
| `sai`, `entra` | De onde sai o dinheiro e para onde vai. Os dois lados **precisam bater** |
| `passos` | Opcional: o passo a passo, em ordem |
| `custo` | Imposto e taxas em reais. Se for zero, diga zero |
| `imposto` | O mesmo imposto, só o número. Obrigatório quando vende com lucro; 0 se for isento |
| `efeito` | Opcional: o que muda no dinheiro do mês. `{"aporte": [{"por_mes": 800, "de": "2027-02", "ate": "2027-12"}], "recebe": [{"quando": "2027-05", "valor": 5000, "texto": "Restituição do PGBL"}]}` |
| `se_nao` | Opcional: o que acontece com a chave **desligada**, abaixo |
| `evita` | Quanto rende ou evita |
| `quando` | Já, no próximo aporte, no vencimento |
| `prazo` | Só se houver data-limite de verdade (AAAA-MM-DD). Aparece no topo da página |
| `mudaria_de_ideia` | O que faria você recomendar outra coisa |

**Movimentos.** `sai`: `{"ativo": "VOO", "valor": "tudo"}` ou um valor em reais. `entra`: `{"ativo", "classe", "valor"}`, mais `objetivo` quando não for longo prazo:
- `"reserva"`, `"imposto"` (separado para pagar depois), ou outro objetivo com data
- `"saida"`: o dinheiro deixa a carteira. Dívida quitada, imposto e IOF pagos agora

Em `entra`, produto que a pessoa ainda não tem leva também `taxa_adm` (Tesouro: 0.2, da custódia), `codigo` (o mesmo de `--mais`) e, se for ação de fora, `domicilio`. Repita em cada mudança que o compra.

Mudança sem dinheiro (seguro, parar de aportar) não leva `sai` nem `entra`. O script recusa venda de ativo que não existe ou acima do saldo. **Confira a tabela "Depois das mudanças"** que ele mostra: se a carteira continua longe da meta, os eventos ou os aportes precisam explicar como ela chega lá.

### O simulador

A página deixa ligar e desligar cada mudança, e `pagina.py` calcula todas as combinações. Você só descreve o que é próprio de cada uma:

- **Desligada, uma mudança normal deixa tudo como hoje.** Não precisa de `se_nao`.
- **Não agir custa por mês** (juros do cartão): `"se_nao": {"texto": "Continua pagando juros", "efeito": {"aporte": [{"por_mes": -3072, "de": "2027-01", "ate": "2027-12"}]}}`.
- **O conselho é não fazer** ("não quite a casa agora"): `se_nao` descreve **fazer**, com `texto`, `sai`, `entra` e o `efeito` (a parcela que sobra). Parcela longa e fixa encolhe com a inflação: divida em etapas de poucos anos, cada uma com o valor em reais de hoje, e diga a hipótese. Aqui o valor é em reais, nunca `"tudo"`.
- **O que uma mudança vende não pode depender de outra** sem necessidade. Se depender, a página trava a chave e diz de qual.

Todas as partes usam o **mesmo retorno**. Só entra o que se calcula: imposto, taxas, parcelas, dinheiro que chega, dinheiro parado. Não crie `efeito` com base em rentabilidade esperada. Trocar um ETF costuma **baixar** a projeção, por causa do imposto: diga isso, e o que a pessoa ganha em troca.

## Se já houve uma análise antes

Leia o `.json` (ou `.md`, das antigas) mais recente. No `resumo`, comece por: o que foi combinado, o que foi feito, o que mudou. Não reabra decisão tomada sem fato novo.

## Decisão pontual

Não gera página. Responda na conversa: resposta em uma frase, a conta, o princípio, o que faria mudar de ideia, a base. Cabe numa tela.
