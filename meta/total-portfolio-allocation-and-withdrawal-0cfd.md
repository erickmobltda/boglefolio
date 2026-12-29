---
titulo: "Total portfolio allocation and withdrawal"
fonte: "https://www.bogleheads.org/wiki/Total_portfolio_allocation_and_withdrawal"
revisado_em: "2026-02-18"
licenca: "CC BY-SA 4.0"
categorias: ["google docs.spreadsheets", "portfolio withdrawals"]
---

# Total portfolio allocation and withdrawal

**Total portfolio allocation and withdrawal** (TPAW) is a free and open-source financial planning tool which uses the "total portfolio" approach to asset allocation and withdrawal.

The total portfolio approach means that the present value of future savings and retirement income, valued using the safe bond rate, is counted as safe bonds in the portfolio. A fixed asset allocation is maintained on this "total portfolio." Retirement withdrawals are calculated by amortizing the total portfolio over retirement years ([amortization based withdrawal](../meta/amortization-based-withdrawal-9009.md)).

The advantage of the total portfolio approach is that total risk is kept consistent from year to year. This has two benefits:

1.  Risk is spread more evenly across years, reducing the total risk that the retiree would need to take to achieve a given expected return.
2.  It prevents surprises like risk increasing unexpectedly as the real value of a pension declines and the retiree relies more heavily on the savings portfolio.

## Sources

The tool is available online at [TPAW Planner](https://tpawplanner.com/). Source code is maintained on [GitHub](https://github.com/bengmathew/tpaw) by forum member Ben Mathew.[^1]

The tool is also available offline as a stand-alone spreadsheet. Download according to your situation and preferences as described in the following sections.

### Planner with Monte Carlo simulation

This planner uses Monte Carlo simulations to show the impact of planning choices. You adjust your plan until you are satisfied with the simulation results.

- For investors in the accumulation phase:
  - Download planner: [Excel](https://docs.google.com/spreadsheets/d/1KRrytcxieLbDY4VnuaKtdoPgXMfFLxLV/edit?usp=sharing&ouid=102598494905177370665&rtpof=true&sd=true)
  - [How to add/delete rows to customize the planner](https://www.bogleheads.org/forum/viewtopic.php?p=6189168#p6189168).

&nbsp;

- For retirees:
  - Download planner: [Excel](https://docs.google.com/spreadsheets/d/1o35aBwkEZKzufGDTrnq2gLQCJDl69H_q/edit?usp=sharing&ouid=102598494905177370665&rtpof=true&sd=true) or [Libre Office](https://drive.google.com/file/d/1-6RqePPTe-iZFB7ghpCkD1LsrFr3dC-3/view?usp=sharing)
  - [How to delete rows to customize the planner](https://www.bogleheads.org/forum/viewtopic.php?p=6186010#p6186010)

### Simulator

While the "Planner with Monte Carlo Simulation" repeats the simulation 500 times by drawing randomly from the given sequence of returns, this simulator calculates withdrawals for only the one given sequence of returns. This is useful for backtesting.

- For investors in the accumulation phase: [Excel](https://drive.google.com/file/d/1wgINwSWUeq3wkVk_1q-6E4w7liolCJx7/view?usp=sharing) or [Google Sheets](https://docs.google.com/spreadsheets/d/1U0YY5-AeiQ0Bz9JvvdT-4pOWNy7syC9RfL2-rssebtI/edit?usp=sharing)
- For retirees: [Excel](https://drive.google.com/file/d/1bGndHrPHejQe6n-8UFXRRW7C0gZuFBEH/view?usp=sharing) or [Google Sheets](https://docs.google.com/spreadsheets/d/1vVdJd_gBo95ddT1Nci9TMAnk998GXCR2BBUG73nKNHg/edit?usp=sharing)

Because historical returns may not match your expectation of future returns, the following spreadsheet provides a way to reduce historical returns to obtain a sequence of returns that better matches your expectations:

- Adjusting historical returns for simulations: [Excel](https://docs.google.com/spreadsheets/d/1PlSTtqw14pOOFM8-bAmcdrkpROgIbZfG/edit?usp=sharing&ouid=102598494905177370665&rtpof=true&sd=true) or [Google Sheets](https://docs.google.com/spreadsheets/d/1miW851zroDKVOBmV9I1c8fIns7VndFyQ_0th5VqEdxg/edit?usp=sharing)

## Theory

### Relation to Merton's strategy

TPAW's allocation and withdrawal strategy aligns with the optimal allocation and withdrawal derived in Merton (1969).[^2] This spreadsheet shows the link between the two strategies. You can enter the inputs for Merton's strategy and obtain the corresponding inputs for TPAW:

- Merton's inputs matched to TPAW inputs: [Excel](https://docs.google.com/spreadsheets/d/1wj3hM-BCL0U0FOd9_nf-uz3_Vq0_1Jy4/edit?usp=sharing&ouid=102598494905177370665&rtpof=true&sd=true) or [Google Sheets](https://docs.google.com/spreadsheets/d/1e1GUsfDn6CHEh8XpTyDJN0q1DmWz7UDIW2xHhUHZOyg/edit?usp=sharing)

### Deviations from Merton's strategy

TPAW deviates from Merton's strategy in the following ways:

- *No borrowing*: While Merton assumes borrowing, TPAW assumes no borrowing. If Merton's strategy calls for borrowing to invest (that is, an asset allocation of more than 100% stocks, likely early on in a career), TPAW uses an asset allocation of 100% stocks instead. And if Merton's strategy calls for borrowing to consume (a possibility in early retirement before pensions begin), TPAW only withdraws whatever is available in the savings portfolio.
- *Extra withdrawals*: Merton's model assumes no extra spending needs in any year. TPAW allows the user to schedule extra withdrawals in desired years through the "essential expenses funded by safe bonds" and the "extra withdrawals funded by risk portfolio" columns.
- *No savings strategy*: Besides the optimal withdrawal strategy during retirement, Merton's model also gives the optimal savings strategy when working. TPAW takes savings as given and does not model the savings decision.

### Model with borrowing

This spreadsheet implements TPAW with borrowing, which brings it closer to Merton's strategy. The assumption that you can borrow as much as you want simplifies calculations. Answers can be obtained with formulas and do not require simulations (for example, what is the probability of withdrawals falling below \$40,000 at age 70?). But it is not directly implementable in a world with borrowing constraints, so be careful when using the spreadsheet to understand if and when borrowing is being assumed, and the consequences of not being able to borrow as assumed. The larger the savings portfolio is relative to future income, the less likely the model is to require borrowing. The model is most likely to call for borrowing (to invest) in early career when the savings portfolio is at its lowest and future savings is at its highest. For people with large pensions relative to savings, it might also call for borrowing (to consume) in early retirement before Social Security and pensions start.

You should use the "Planner with Monte Carlo Simulation" above to ensure that your strategy will work well without borrowing. If you do not want to explore the theory behind TPAW and are looking for the quickest route to an implementable strategy that does not involve borrowing, you can ignore this spreadsheet and rely solely on the "Planner with Monte Carlo Simulation" above to devise your strategy.

- For investors in the accumulation phase: [Excel](https://drive.google.com/file/d/1sN2JG8gRB2DAOvfD7AvFD3cEdrhvMFl9/view?usp=sharing) or [Google Sheets](https://docs.google.com/spreadsheets/d/1QlQDb_eZUc2T8XczTSZWgCK8eq6VunAjcz51H_6G42w/edit?usp=sharing)
- For retirees: [Excel](https://drive.google.com/file/d/1a_QaHxaqlmAG0OFJ_ZxnKUtCUUcOuB10/view?usp=sharing) or [Google Sheets](https://docs.google.com/spreadsheets/d/1cpyv2WfIt-u4Fc7WzcGTTwsm9edS-ThV54m5ILWhUWM/edit?usp=sharing)

### Sequence of return risk

Sequence of return risk is the risk that poor returns occur when a savings portfolio is large (typically around the start of retirement) and are not fully compensated by good returns that occur when the savings portfolio is small (typically early career and late retirement). This leads to concern that a market crash right around retirement can permanently damage a retirement because portfolios are at their peak value and very sensitive to returns.

TPAW manages this risk by maintaining a fixed asset allocation on the total portfolio, and using amortization based withdrawals. This results in a strategy that is well diversified across time, making the outcome less sensitive to the timing of returns. A crash and subsequent recovery would have no harmful effect on retirement, even if it occurred just before retirement and when the savings portfolio is at its peak. During retirement, no matter when the crash occurs, the loss would be limited to reduced income during the depressed years. The income will recover fully if and when the market recovers. There would be no permanent damage to the portfolio that persists after the market has recovered.

## Support

Ongoing discussion and support is in Bogleheads® forum topic: [Total portfolio allocation and withdrawal (TPAW)](https://www.bogleheads.org/forum/viewtopic.php?t=331368)

## References

## External links

- [Merton's portfolio problem](https://www.bogleheads.org/wiki/wikipedia%3AMerton%27s_portfolio_problem) - Wikipedia
- [Total portfolio allocation and withdrawal (TPAW)](https://www.bogleheads.org/forum/viewtopic.php?t=331368)

*(Tabela ou planilha incorporada: nao veio na exportacao, ver a fonte.)*

[^1]: [TPAW - License](https://tpawplanner.com/license), TPAW Planner

[^2]: Robert C. Merton, [Lifetime Portfolio Selection under Uncertainty: the Continuous-Time Case](https://www.researchgate.net/profile/Robert-Merton-2/publication/24092971_Lifetime_Portfolio_Selection_under_Uncertainty_The_Continuous-Time_Case/links/54d0b8060cf298d656683a31/Lifetime-Portfolio-Selection-under-Uncertainty-The-Continuous-Time-Case.pdf), The Review of Economics and Statistics, 1969
