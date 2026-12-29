---
titulo: "Value averaging"
fonte: "https://www.bogleheads.org/wiki/Value_averaging"
revisado_em: "2026-09-25"
licenca: "CC BY-SA 4.0"
uso_no_brasil: "direto"
categorias: ["portfolios"]
---

# Value averaging

**Notice:** *Value Averaging* is for experienced investors. You may need to hold funds in reserve, such as a money market fund, to cover additional contributions needed during market declines. Managing this cash flow adds further complications. For help, please ask in the [forum](https://www.bogleheads.org/forum/index.php).

**Value averaging** uses a formula, shown below, to guide how much you invest into a given investment at a specific time. The emphasis is on establishing a portfolio target value or "value path". Value averaging aims to periodically increase the investment's value by this calculated amount.

Whenever a portfolio under-performs, you will have to make a larger investment to make up for the under-performance. The converse is also true, so that if the portfolio outperforms its targeted rate of return, then then you do not purchase more shares. You can think of value averaging as a combination of [dollar cost averaging](https://www.bogleheads.org/wiki/dollar_cost_averaging) and portfolio [rebalancing](rebalancing.md).[^1]

Former Harvard professor Michael E. Edleson introduced value averaging in his book *[Value Averaging](https://www.bogleheads.org/wiki/Special:BookSources/978-0-470-04977-8)*, first published by Wiley in 1988.[^2]

## How value averaging works

The key idea is to create a *Value Path* which will describe the investment’s target level for each time period. You must simply make the proper investment or sale at each period so that the holdings are equal to the target value.

The variables and the formula for the Value Path are as follows.[^3]

Variables:

- **t** = Time period (can be months, quarters, years, etc.)
- **V_(t)** = Target value of investment at time period **t**
- **C** = Target initial contribution per period
- **r** = Expected rate of growth per period of investment
- **g** = Expected rate of growth per period of contribution
- **R** = Average rate of growth of investment and contribution

To simplify the calculation, we will set **R** = (**r** + **g**) / 2. Thus, **R** is just an average of the growth rates of the investment and the contribution amount.

Now, the formula for the Value Path:

  
**V_(t)** = **C** × **t** × (1 + **R**)**^(t)**

Now, you can simply use this formula to generate a Value Path for your investment. There are two different approaches for this depending on your needs. If you have a specific goal in mind, for example you need \$100,000 in 10 years for your son’s college expenses, you can start with the final value of the Value Path and use that to determine the required value of your initial contribution (**C**). So, for our example, if we were working with monthly time periods, we would want **V₁₂₀** = 100,000. Then, we solve **V₁₂₀** = **C** × 120 × (1 + **R**)**¹²⁰**.

On the other hand, if you have no specific savings goal but do know the amount of initial contribution that you are comfortable with, then you can plug in a value of **C** and solve for all the values of **V_(t)**.

It is a good idea to use a spreadsheet to create your Value Paths and track your progress. An important thing to remember about the Value Path is that you should remain flexible and update your Value Path if circumstances change. For instance, if the rate of growth for your investment or your ability to contribute changes, you should re-calculate the Value Path from your current point.

The Value Path formula depends heavily on your estimates of the rate of growth of the investment asset. Because of this, it is very important to provide as realistic rates as possible.

## Example

The following spreadsheet table compares value averaging with [dollar cost averaging](https://www.bogleheads.org/wiki/dollar_cost_averaging):

*(Embedded table or spreadsheet: not included in the export, see the source.)*\
*(Embedded table or spreadsheet: not included in the export, see the source.)*

## Cautions and qualifications

- Value averaging adds a growth factor (by formula, consisting of estimates of both the investment's return as well as growth in the contribution level) to the regular periodic investment of savings flows. If your contribution amount is not expected to grow, you should set this factor at 0% so that investment growth is the only growth variable.
- Value averaging may need both purchases and sales of the underlying investment, based on the investment performance of the investment. It requires a cash account for prospective purchases as well as any sales proceeds.
- Value averaging sales can realize taxable capital gains. You might want to restrict it to tax advantaged accounts; or alternately, adopt a policy constraint forbidding or delaying sales in the taxable account.
- You have to be careful in a declining market, as you will need to have additional funds available for investment. As time progresses and the account value grows, you may need even more funds to reach the amount required for the chosen period. If the market is volatile near the end of the investing time frame, you will need a lot of additional funds. This may catch investors unprepared for this additional savings requirement.
- Value averaging most often provides a lower average cost per share than does DCA, and also provides for a higher internal rate of return (IRR). This does not, however, mean that value averaging will result in a higher realized profit.[^4]

## See also

- [Dollar cost averaging](https://www.bogleheads.org/wiki/Dollar_cost_averaging)

## External links

- [Choosing Between Dollar-Cost and Value Averaging](https://www.investopedia.com/articles/stocks/07/dcavsva.asp) - Investopedia
- [DCA versus Value Averaging](https://www.financialwisdomforum.org/gummy-stuff/DCA-vs-VA.htm) - gummy stuff
- [How Value Averaging adds Value](https://web.archive.org/web/20131206124712/https://valueaveraging.ca/docs/Study_How_Value_Averaging_adds_Value.pdf) - Bruce Ramsey (November 15, 2010)
- [Questions on Value Averaging](https://www.bogleheads.org/forum/viewtopic.php?t=85583)

### Bibliography

\|

- Paul S. Marshall, "[A Statistical Comparison Of Value Averaging vs. Dollar Cost Averaging and Random Investment Techniques](https://web.archive.org/web/20240419044005/https://www.financialdecisionsonline.org/archive/pdffiles/v13n1/marshall.pdf)", Journal of Financial and Strategic Decisions Volume 13, Number 1, Spring 2000.

[^1]: Bruce Ramsey, [The Value Averaging Investment Strategy](https://www.valueaveraging.ca/research/The%20Value%20Averaging%20Investment%20Strategy.pdf), VA Investment Software

[^2]: Michael E. Edleson, *Value Averaging: The Safe and Easy Strategy for Higher Investment Returns*, Wiley, 2006

[^3]: [Value Averaging](https://www.sigmainvesting.com/advanced-investing-topics/value-averaging), Sigma Investing, 2007

[^4]: Simon Hayley, [Value Averaging and the Automated Bias of Performance Measures](https://ssrn.com/abstract=1606347), March 11, 2011. Available at SSRN.
