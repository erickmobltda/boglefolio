---
titulo: "Taxable equivalent yield"
fonte: "https://www.bogleheads.org/wiki/Taxable_equivalent_yield"
revisado_em: "2023-07-25"
licenca: "CC BY-SA 4.0"
uso_no_brasil: "nao"
categorias: ["tax considerations"]
---

# Taxable equivalent yield

> **Arquivo:** conteúdo específico de outro país ou sem uso direto no Brasil. Não aplique a residente no Brasil.

**Taxable equivalent yield** (TEY) is a method to compare the after-tax return of fixed-income investments that have different rates of taxation.

When buying fixed-income securities ([Treasury bonds](../../wiki/renda-fixa/treasury-bond.md), in-state and out-of-state [municipal bonds](../produtos-eua/municipal-bonds.md), [corporate bonds](../../wiki/renda-fixa/corporate-bonds.md), [certificate of deposits](../../wiki/renda-fixa/certificate-of-deposit.md) (CD), etc) or bond or [money market](../../wiki/renda-fixa/money-markets.md) funds in taxable accounts, you want to compare yields on an taxable-equivalent basis, since each of these may be taxed differently. What matters is the yield you have left to spend after you pay income taxes. Of course inflation is a factor too, but this article discusses only tax equivalence.

You can compare either after tax yield (ATY), or equivalent before tax yield, which is called taxable equivalent yield (TEY). The convention seems to be to do the latter, probably because most quoted yields are taxable yields.

## Examples and usage

For example, sometimes short-term Treasury bonds have lower rates than High Yield Savings Accounts (HYSAs) but are not subject to state and local income tax. So, if you pay state income tax, the TEY of a short-term Treasury could be higher than the TEY of the HYSA, even though the HYSA interest rate is higher than the Treasury yield. To compare a product with a lower interest rate but subject to lower tax to a product that has a higher interest rate but higher taxes, you can calculate a TEY.

A second example. Suppose that your [marginal tax rate](marginal-tax-rate.md) is 25% with no state tax, a corporate bond yields 4%, and a municipal bond yields 3%. The ATY of the corporate bond is 3%, equal to the tax-free yield of the municipal bond. Alternatively, you could say that the municipal bond has a 4% TEY, since it has the same after-tax yield as a taxable bond yielding 4%. Both numbers tell you that the two bonds have the same effective yield for you.

Calculate using either a [calculator](../../wiki/referencia/tools-and-calculators.md) or the following formulas.[^1][^2] For derivations of these formulas, see: [Taxable equivalent yield (math)](taxable-equivalent-yield-math.md).

## Definitions

- $`ATY`$ - After Tax Yield.
- $`f`$ - Total federal marginal tax rate, include NIIT, AMT, and any other items that affect your [marginal tax rate](marginal-tax-rate.md). Your marginal tax rate is not necessarily the same as your top tax bracket.
- $`s`$ - Total state marginal tax rate: include state AMT and any other items that affect your actual marginal tax rate.
- $`TEY`$ - Taxable Equivalent Yield
- $`tt`$ - Total marginal income tax rate applicable to fully taxable fixed income (including federal tax, state tax, NIIT, AMT, etc.).
- $`Y`$ - Yield.

All TEY formulas start with the form: $`TEY = \frac{ATY}{1-tt}`$

## Municipal bonds

*See also: [Municipal bonds](../produtos-eua/municipal-bonds.md)*

### In-state municipal bond

If not itemizing deductions:

``` math
TEY = \frac{Y}{1-tt}
```
and $`ATY = Y`$

If itemizing deductions, and you can fully deduct state income tax:

``` math
TEY = \frac{Y}{(1-f)\times (1-s)}
```

### Out-of-state municipal bond

If not itemizing deductions:

``` math
TEY = \frac{Y \times (1-s)}{1-tt}
```
and $`ATY = Y \times (1-s)`$

If itemizing deductions, and you can fully deduct state income tax:

``` math
TEY = \frac{Y}{1-f}
```

## US Treasury bonds

*See also: [Treasury bond](../../wiki/renda-fixa/treasury-bond.md)*

If not itemizing deductions:

``` math
TEY = \frac{Y \times (1-f)}{1-tt}
```
and $`ATY = Y \times (1-f)`$

If itemizing deductions, and you can fully deduct state income tax:

``` math
TEY = \frac{Y}{1-s}
```

## Taxable bonds or high yield savings account

No TEY formula is required for fully taxable fixed income (e.g., HYSA, fully-taxable money market fund), since the TEY is just the stated yield.

``` math
TEY = Y
```
(for fully taxable fixed income)

## Top tax bracket vs total marginal tax rate

Your top tax bracket is not necessarily the same as your total marginal tax rate when using these formulas. For more, see: [marginal tax rate](marginal-tax-rate.md). In brief, you may need to factor in some of the following to determine your total marginal tax rate:

- Itemized deductions
- [Additional Medicare Tax](https://www.irs.gov/taxtopics/tc560)
- [ACA net investment income tax](aca-net-investment-income-tax.md)
- [State Alternative Minimum Tax](https://taxfoundation.org/state-individual-alternative-minimum-tax-2019/)
- [Federal Alternative Minimum Tax](https://www.irs.gov/taxtopics/tc556)

## General rules

- Higher income tax brackets obtain more benefit from tax-advantaged products. While tax-advantaged fixed income products and municipal bonds may advertise TEY, the AFTER tax yield is most important as each individual's marginal tax rate is different.
- Computing the TEY becomes more complex if you are near the top of a tax bracket and any additional income would be split across two or more tax brackets. This is where "what if" financial spreadsheet modeling for households can be really valuable for evaluating potential investments.
- US Treasury bonds are exempt from state and local income taxes but subject to federal income taxes.
- In-state municipal bonds are exempt from federal, state, or local income taxes.
- Out-of-state municipal bonds are exempt from federal income tax but subject to state and local income taxes.
- Taxable bonds or high yield savings account are subject to federal, state, and local income taxes.

## See also

- [Tax basics](tax-basics.md)
- [Tax estimation tools](tax-estimation-tools.md)

## External links

- [Tax-Equivalent Yield Explained: Definition, Calculation, Examples](https://www.investopedia.com/terms/t/taxequivalentyield.asp) on Investopedia. Retrieved 2023-02-01.
- [Fixed Income: Taxable-Equivalent Yields for Individual Bonds](https://digital.fidelity.com/prgw/digital/taxyieldcalc/), Fidelity. Retrieved 2023-02-01.
- [Vanguard Money Market Yield Analyses](https://www.gebele.com/charts-and-graphs/mm-yields). Retrieved 2023-02-01. (From: [Taxable Equivalent Yield (TEY)](https://www.bogleheads.org/forum/viewtopic.php?p=4825496).)
- [Retiringwhen's Money Market Optimizer Spreadsheet - Releases, Bugs, etc.](https://www.bogleheads.org/forum/viewtopic.php?t=401821). Retrieved 2023-07-24.
- [Kevin M's Vanguard MM Funds TEY vs Date Spreadsheet](https://docs.google.com/spreadsheets/d/1xYVmM-a1POETySkBTtr25Ezd8_3MzKo43G_xv-CmwG8). Retrieved 2023-02-15.
- [Which Vanguard Money Market Fund?](https://thefinancebuff.com/which-vanguard-money-market-fund.html), The Finance Buff. Retrieved 2023-02-01.
- [Tax Equivalent Yield Calculator Updated](https://thefinancebuff.com/tax-equivalent-yield-calculator-updated.html), The Finance Buff. Retrieved 2023-02-03.
- [Which Vanguard Money Market Fund Is the Best at Your Tax Rates](https://thefinancebuff.com/best-vanguard-money-market-fund-your-tax-rates.html), The Finance Buff. Retrieved 2023-04-07.
- [Which Schwab Money Market Fund Is the Best at Your Tax Rates](https://thefinancebuff.com/best-schwab-money-market-fund-your-tax-rates.html), The Finance Buff. Retrieved 2023-05-03.
- [Which Fidelity Money Market Fund Is the Best at Your Tax Rates](https://thefinancebuff.com/best-fidelity-money-market-fund-your-tax-rates.html), The Finance Buff. Retrieved 2023-05-03.

[^1]: [Taxable Equivalent Yield (TEY)](https://www.bogleheads.org/forum/viewtopic.php?t=248539), Retrieved 2023-02-02

[^2]: [Bond Fund Yield Calculator](https://thefinancebuff.com/files/calculators/Bond-Funds-Yield-Calculator.html), The Finance Buff
