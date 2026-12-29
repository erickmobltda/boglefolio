---
titulo: "Marginal tax rate"
fonte: "https://www.bogleheads.org/wiki/Marginal_tax_rate"
revisado_em: "2026-12-26"
licenca: "CC BY-SA 4.0"
categorias: ["pages requiring annual tax updates", "tax considerations"]
---

# Marginal tax rate

**Marginal tax rate** is the tax rate on a *change* in income (that is, change in tax relative to change in income). To emphasize the "change" calculation, the marginal rate is often described as the tax rate on the "next dollar" or "last dollar" of income.[^1][^2][^3][^4][^5][^6] However, due to the way the tax code is written (particularly the requirement to use the tax tables, but for other aspects as well), actual tax rates on a single dollar change can be misleading. For useful numbers, the marginal tax rate is often either calculated on a larger change in income, or by using an approximate form of the tax code.

The marginal tax rate is often the same as the individual's *tax bracket*, but not always.[^7][^8]

A marginal tax rate is ***not*** the average (also known as "effective") tax rate paid on your entire income.[^9]

Marginal tax rates are useful in many contexts for making decisions, because they describe the effect of a particular change. While the average tax rate is interesting to know, it doesn't help in [making decisions](../regras-eua/marginal-tax-rate-0d27.md) the same way the **marginal tax rate** can.

## Calculation

Assuming that your marginal tax rate is equal to your tax bracket, calculated using your taxable income (Adjusted Gross Income minus deductions), is often correct. However, due to the complexity of the tax code, the actual marginal rate can be much different. Income can also phase out benefits and phase in additional taxes. For a single filer with \$10K long term capital gains (LTCG), if nominally in the 12% bracket but an additional dollar of ordinary income pushes a dollar of LTCG from its 0% bracket to its 15% bracket, the marginal rate on that ordinary income is 27% as shown below. The 27% is the sum of 12% on the ordinary income dollar, plus the 15% on the LTCG dollar.

||
||
||

**Ordinary income marginal tax rate when causing LTCGs to be taxed**[^10]

For visual learners, charts such as the one above may be generated for individual households using the [personal finance toolbox](https://www.bogleheads.org/wiki/Tools_and_calculators#Personal_finance_toolbox) Excel spreadsheet.[^11], which handles most common tax situations.

#### Example

A single taxpayer earns \$80,000 gross income. After taking the federal standard deduction of \$16,600 and deducting another \$10,000 contribution to a [401(k)](../regras-eua/401-k-00ac.md), their taxable income is \$53,400, putting them in the 22% federal tax bracket. Assuming no phase-outs, their marginal tax rate is 22%, meaning each additional dollar earned results in an additional 22 cents of federal income tax. The total federal income tax due for this individual is \$6,290 (\$1,280 in the 10% bracket, \$4,707 in the 12% bracket, and \$303 on the last \$1,375 in the 22% bracket; see: [Tax bracket](../regras-eua/progressive-tax-bfde.md)), for an "average" tax rate of only 7.87% relative to gross income or 11.78% relative to taxable income.

### State taxes

*Ver tambem: [State income taxes](../regras-eua/state-income-taxes-a67a.md)*

Your state income tax rate adds to your federal income tax rate. For example, if your federal tax bracket is 24%, your state tax bracket is 8%, you aren't affected by credits, phase-outs, etc., and can't deduct the additional state tax, an extra \$1 of income would cause you to pay 8 cents in state tax and 24 cents in federal tax, so your marginal rate is 32%. If you can deduct the additional state tax, the 8 cents in state taxes mean that you pay federal tax on only 92 additional cents, which is 22.08 cents of federal tax (22.08% = 92 cents × 24%) and a marginal rate of 30.08% = (22.08% + 8%). To get this marginal tax benefit, you need to itemize deductions, and your state and local taxes need to be below the SALT limit which phases out at high income.

### Social Security benefits

*Ver tambem: [Taxation of Social Security benefits](../regras-eua/taxation-of-social-security-benefits-2d41.md)*

Taxation of Social Security benefits causes many moderate-income retirees to be subject to a much higher marginal tax rate than their tax bracket. If you are in the range in which [Social Security](../regras-eua/social-security-1bc1.md) becomes taxable, each additional \$1 of income causes an extra 50 or 85 cents of Social Security to be taxable at the same tax rate, until 85% of the whole benefit is taxable. If you are in the 12% bracket and each \$1 causes an extra 85 cents to be taxable, that extra \$1 of income increases your taxable income by \$1.85, with 22.2 cents due in tax giving you a marginal tax rate of 22.2%. If you are in the 22% bracket and each \$1 causes 85 cents to be taxable, your marginal tax rate is 40.7%. This phase-in of taxation can cause a "hump" in marginal rate over an income range, above which the marginal rate drops back down once the maximum 85% of Social Security benefits are taxable. Retirees near this range may choose to alter their tax strategy, to try to either fall just before the range, or far above it.

### Section 199A deductions

The 2018 Tax Cuts and Jobs Act allows certain types of businesses to deduct 20% of certain types of income, called Qualified Business Income (QBI). Every \$1 of QBI causes only 80 cents of additional taxable income. So, if you are in the 24% tax bracket, it results in 19.2 cents of additional tax, and your marginal federal tax rate is 19.2%. For a "Specified Service Trade or Business" subject to the phase-outs of the Section 199A deduction (\$208,300-\$283,300 single and \$416,600-\$566,600 married filing jointly, as of 2027), the marginal tax rate gets more complicated and varies over the phase-out range; see an analysis [here](https://www.bogleheads.org/wiki/Tax_analysis). Maximum federal marginal tax rates in the phase-out range can be 66.6% or higher.

### Child Tax Credit phase-out

The 2018 Tax Cuts and Jobs Act offers a tax credit of \$2,000 per qualifying child, with phase-out of \$50 credit reduction for every \$1,000 above the limits of \$200,000 Modified Adjusted Gross Income for single filers and \$400,000 MAGI for married filers. Each additional dollar of income over these limits reduces the credit by 5 cents (\$50/\$1,000), raising the marginal tax rate by 5% until the credit is phased out completely, over a range of \$40,000 per child.

### Student loan interest deduction phase-out

Qualifying student loan interest is capped at \$2,500 per return for either single or married joint filers (married separate filers can't deduct student loan interest). The phase-out for this deduction is between \$90,000-\$105,000 Adjusted Gross Income for single filers and \$180,000-\$210,000 for married joint filers. Both of these phase-outs are usually in the 22% bracket. For single filers, each additional dollar of income causes ~16.67 cents (\$2,500/\$15,000) of interest to become non-deductible, generating ~3.67 cents (~16.67 × 22%) of addition tax, so the marginal tax rate is increased by ~3.67%. For married joint filers, each additional dollar of income causes ~8.33 cents (\$2,500/\$30,000) of interest to become non-deductible, generating ~1.83 cents (~8.33 × 22%) of addition tax, so the marginal rate is increased by ~1.83%. If the taxpayer paid less than \$2,500 in qualifying student loan interest, the marginal rate increase would be proportionally less.

### Long-term capital gains and qualified dividends

*Ver tambem: [Qualified dividend](../regras-eua/qualified-dividend-a2f3.md)*

Long-term capital gains and qualified dividends are taxed at a reduced rate by the IRS: either 0%, 15%, or 20% depending on income. Additionally, the IRS assesses the [Net Investment Income Tax (NIIT)](../regras-eua/aca-net-investment-income-tax-da5c.md) on the lesser of investment income and MAGI over \$200,000 for single filers or \$250,000 for married joint filers. For high earners this can result in a federal marginal rate on long-term capital gains and qualified dividends of up to 23.8%.

### Payroll taxes

*Ver tambem: [Payroll tax](https://www.bogleheads.org/wiki/Payroll_tax)*

The IRS assesses Payroll Taxes (also called FICA Taxes) on [earned income](../geral/earned-income-10a6.md) (wages). The tax has three components:

- Social Security tax on individual wages up to the Social Security Wage Base (\$192,300 in 2027): 6.2% paid by the employee and 6.2% paid by the employer
- Medicare tax on all individual wages: 1.45% paid by the employee and 1.45% paid by the employer
- Additional Medicare Tax on wages over \$200,000 for single taxpayers and \$250,000 for married couples filing jointly: 0.9% paid by the employee

Payroll taxes increase your marginal tax rate on earned income above the level of just income tax. Most sources do not include payroll taxes when discussing marginal tax rates. The reason is that the most common use of marginal tax rates is making investment decisions, either calculating after-tax rates of return or deciding between Traditional and Roth contributions. For both of these purposes, payroll taxes do not come into play, because payroll taxes are not assessed against investment income, and Traditional contributions are not payroll tax-deductible. However, for other purposes (see below, [using the marginal rate](#Using_the_marginal_rate "wikilink")), payroll taxes would need to be included.

#### Self-employed payroll taxes

Self-employed taxpayers (either sole proprietors or incorporated) are required to pay both halves of payroll taxes. Sole proprietors pay payroll tax on [IRS Schedule SE (Form 1040)](https://www.irs.gov/pub/irs-pdf/f1040sse.pdf). Schedule SE scales down self-employed business income by a factor of 92.35%, so that the employer half of payroll tax is tax-deductible, the same as it would be for a corporation. Therefore, the marginal tax rate on self-employment income is not exactly the same as the payroll tax rates.

For income less than the Social Security Wage Base (SSWB), each additional dollar of business income results in ~14.13 cents (92.35% × 15.3%) of payroll tax, of which half (~7.06 cents) is deductible against income tax. If the taxpayer has a marginal income tax rate of 22%, the total marginal tax rate on business income would be **~34.57%** ((1 - 7.06%)×22% + 14.13%), significantly less than the 37.3% (22% + 15.3%) which would result if employer payroll taxes were not deductible.

For income above the SSWB, each additional dollar of business income results in ~2.68 cents (92.35% × 2.9%) of payroll tax, of which half (~1.34 cents) is deductible against income tax. If the taxpayer has a marginal income tax rate of 22%, the total marginal tax rate on business income would be **~24.38%** ((1 - 1.34%)×22% + 2.68%).

If the additional business income were also deductible under [Section 199A](#Section_199A_deductions "wikilink"), then the marginal tax rates would be **~30.18%** ((1 - 7.06% - 20%)×22% + 14.13%) and **~19.98%** ((1 - 1.34% - 20%)×22% + 2.68%) respectively.

## Special cases

### Marginal rate less than zero

A negative marginal tax rate means that the government, in effect, *subsidizes* additional income, rather than taxes it. For example, with a marginal tax rate of -10%, an additional \$100 of income results in a *decrease* of tax liability by \$10. Negative marginal federal income tax rates commonly occur in the United States due to the [Earned Income Tax Credit (EITC)](https://en.wikipedia.org/wiki/Earned_income_tax_credit). The EITC is a [refundable](../regras-eua/federal-tax-credits-for-individuals-6326.md) credit, meaning it can lower an individual's total tax liability below zero, so they can receive an overall refund for the tax year. If you include FICA taxes, the marginal (federal income plus FICA) tax rates do not go negative.

### Marginal rate of zero

A tax with a marginal rate of zero is a fixed-amount tax, such as a tax of \$100 on every house rather than a percentage of the value of the house.

### Flat rate tax

A flat rate tax has a constant marginal tax rate. Sales taxes and property taxes are normally flat, a fixed percentage of the value. Income taxes in some states are almost flat; typically, there is a fixed amount (such as a standard deduction) which is exempt from tax, and everyone making more than that fixed amount pays the same marginal tax rate, so the average tax rate varies.

### Marginal rate greater than 100%

A marginal tax rate of greater than 100% means that a taxpayer's total tax liability increases faster than their income, meaning they take home less money the more they earn. Generally, tax codes are written to try to avoid situations where marginal tax rates are greater than 100%, due to the obvious disincentive for work and economic productivity it would create. Nonetheless, tax analysts sometimes find cases under current or proposed tax laws where a combination of additional tax, loss of subsides, and other factors combine to create effective marginal tax rates greater than 100%.[^12] When they do occur, most often such rates are for rare situations and over only a small range of income.

Abrupt changes in tax liability with income can produce "spikes" in marginal tax rates far greater than 100%, see [below](#Spikes_in_marginal_tax_rates "wikilink").

### Spikes in marginal tax rate

When a tax kicks in or a benefit is lost abruptly, as opposed to being phased in or out gradually, the calculated marginal tax rate on the income that causes the change can be very large. For example, in a case analyzed in the [Traditional versus Roth](../regras-eua/traditional-versus-roth-d912.md) article, an additional \$200 [Saver's credit](../regras-eua/saver-s-credit-4f7b.md) is earned for a \$12,500 retirement savings contribution. The last dollar that gains the additional credit has a calculated marginal savings rate of **20,000%** (\$200/\$1), and if calculated using the last cent the marginal savings rate is **2,000,000%** (\$200/\$0.01). These numbers are correct, but are not as useful for making decisions because they only apply to a tiny amount of savings or income. In this case, it would be more useful to calculate the rate over the entire contribution necessary to gain the credit; that rate is **1.6%** (\$200/\$12,500) in addition to other components of the overall rate. This figure is a better reflection of the value in making that contribution. For those very close to a spike in a marginal rate, even the rate over the entire change may be high; if only \$500 savings were necessary to earn a \$200 credit, the savings rate would be the rate on the \$500 plus 40% (\$200/\$500).

On the income side, [Worth pushing through the Social Security hump and/or IRMAA cliffs?](../regras-eua/traditional-versus-roth-examples-23ac.md) discusses similar situations.

## Multiple rates and combined rates

Note that you may have a different marginal tax rate on different types of income and savings. Consider the State Tax example above, with a marginal rate on ordinary income of 32%. The marginal tax rate on [Treasury bonds](../geral/bond-basics-fe47.md) (which are fully taxed by federal, not taxed by the state) is only 24%. The marginal tax rate on capital gains is 15% federal but probably fully taxed by the state at 8%. If additional state tax is deductible, then the marginal rate on capital gains will be 21.08% (15% + 8% - (24% x 8%) for deduction of the state tax), otherwise 23%. For either single or married joint filers, Section 199A Qualified Business Income (QBI) will have a different marginal rate than non-QBI, and if the Section 199A deduction is being phased out, the rates will be variable. An investor with a small business and a reasonably simple portfolio could have at least *eight* separate marginal rates for different types of income and savings:

- [Earned income](../geral/earned-income-10a6.md), subject to income tax, phase-outs, and [payroll tax](https://www.bogleheads.org/wiki/Payroll_tax) (including the Additional Medicare Tax)
- Investment income, subject to income tax, phase-outs, and [Net Investment Income Tax (NIIT)](../regras-eua/aca-net-investment-income-tax-da5c.md)
- Long-term capital gains and qualified dividends, subject to reduced income tax rates, phase-outs, and NIIT
- Section 199A Qualified Business Income (QBI), subject to income tax and phase-outs but offering the QBI deduction
- Social Security income, taxed as income at a rate determined by the Social Security Benefits Worksheet in [IRS Form 1040 Instructions](https://www.irs.gov/pub/irs-pdf/i1040gi.pdf)
- Treasury bond income, subject to federal income tax and phase-outs, but exempt from state income tax
- Municipal bond income, tax-free, except for the phase-in of Social Security benefits
- Marginal savings rate for tax-deferred contributions may be different from the marginal tax rate on income due to the [Saver's Credit](../regras-eua/saver-s-credit-4f7b.md)

[Combining this effect with Social Security benefits](../meta/social-security-tax-impact-calculator-9a43.md) can produce even higher rates. Consider a taxpayer in the 85% phase-in of Social Security taxations, with ordinary income in the 12% tax bracket but some qualified dividends taxed at 0% and some at 15%. An additional \$1 of ordinary income makes 85 cents of Social Security taxable. The \$1.85 is itself taxed at 12%, but it also causes \$1.85 of qualified dividends to be taxed at 15% rather than 0%, so the marginal tax rate is 27% on the \$1.85. The taxpayer's overall tax rate is thus:

- traditional IRA distributions is 49.95%
- qualified dividends is 37.95%
- Social Security income is 11.475%

Not all high marginal rates are unfavorable. For example, due to the saver's and earned income credits, marginal savings rates can be much higher than the tax bracket would suggest.

## Using the marginal rate

Understanding how marginal rates affect the consequences of your financial choices can help you make better choices. Some examples are given below.

### Marginal return of additional income

The marginal tax rate tells the taxpayer how much of each additional dollar they earn they get to keep. For this reason, those who can control how much income they earn might choose to work just up to the point that their marginal tax rate jumps up.

### After-tax value of investments

The marginal tax rate determines the relative after-tax value of different investments. The after-tax rates of return using the formula:

$\begin{align}
\text{[after-tax return]} & = \text{[before-tax return]} \cdot \left ( 1-\text{[marginal tax rate]} \right )
\end{align}$

Consider the individual from the State Taxes section above, considering three bond investments: a [corporate bond](../geral/corporate-bonds-1c5c.md), a [Treasury bond](../geral/treasury-bond-cd80.md), and a [municipal bond](../geral/municipal-bonds-d53c.md) from the individual's state. The corporate bond is fully taxable at both federal and state levels, and state income tax is federally deductible. The Treasury bond is taxable at the federal level, but not state. The municipal bond is tax-free at both federal and state levels. Assume each bond is purchased at par value. The after-tax returns of each investment are as follows:

| Investment     | Yield | Marginal Tax Rate | After-Tax Return |
|----------------|-------|-------------------|------------------|
| Corporate Bond | 4.00% | 30.08%            | 2.797%           |
| Treasury Bond  | 3.50% | 24%               | 2.660%           |
| Municipal Bond | 3.00% | 0%                | 3.000%           |

Assuming no other factors (such as risk) are being considered, the municipal bond has the highest after-tax return and would therefore be the best investment.

### Traditional vs. Roth

*Ver tambem: [Traditional versus Roth](../regras-eua/traditional-versus-roth-d912.md)*

Deciding between Traditional and Roth contributions is another use for marginal rates. In general, Traditional contributions are better as long as your *predicted* marginal tax rate in the future is lower than your marginal tax rate now. Roth contributions are better when your *predicted* marginal tax rate in the future is higher than your marginal tax rate now. Predicting future tax rates can be difficult; it depends on future tax laws, long-term investment performance, and your ability to continue to make contributions over many years. See that article for more details and strategy.

You should also recognize that, over the range of allowable retirement contributions, the marginal tax rate may vary considerably, at breakpoints in the tax bracket structure and when phase-outs come into play. In those cases, splitting contributions between Traditional and Roth may be the best strategy.

## Appendix: Marginal rates explained

**Aviso (notice):** This section explains why the differential calculus concept of a derivative for tax rate is often not useful in personal finance, but calculating the marginal rate with a difference equation is useful. It is intended for those familiar with calculus and is not necessary for understanding the concepts presented in the previous sections.

The tax code, particularly when taxable income is under \$100,000 and Tax Tables are used, produces a very non-smooth function of tax vs. income. With the Tax Tables, for most changes in income the tax does not change at all, but every \$50 there is a step change.

### Comparison of difference vs. derivative

Your income increases from \$20,000 to \$20,100; which provides you with \$100 of extra income. This additional \$100 of income results in \$15 of additional tax. The marginal rate is therefore 15% = \$15 / \$100.

$$\begin{align}
{marginal\ tax\ rate\ at\ income\ of\ $20,000} = \frac{tax(20,000 + 100) - tax(20,000)}{(20,000 + 100) - (20,000)} \end{align}$$

$$\begin{align}
{marginal\ tax\ rate(I)} = \frac{tax(I + \Delta) - tax(I)}{\Delta}
\end{align}$$

The last equation above is the general form for calculating the tax rate for the given change of income. The step below will be familiar to those who remember differential calculus, but is not recommended for use with tax calculations when the tax function is non-smooth, due to the lack of useful information it provides.

$$\frac{df(x)}{dx} = \lim_{\delta\rightarrow 0} \frac{(f(x+\delta)-f(x))}{\delta}$$

### As a partial derivative

A *partial* derivative indicates that the tax is not a function of one income, e.g. total income, but several different types of income. For example, wages and capital gains. So we have not a function of one variable **tax(income)** but a function of two variables **tax(wages,gains)**.

A partial derivative of a function of two or more variables is just the derivative if we change one variable and leave the others constant. This is how marginal tax rates are usually calculated. Refer to the previous example. At an income of \$20,000, the marginal tax rate on wages is 15% because an extra \$100 of wages increase taxes by \$15. However, the marginal tax rate on capital gains is 0% because an extra \$100 of capital gains results in \$0 extra tax.

The same concept applies to the difference form of the calculation: one independent variable changes while the others are held constant.

## Notes

## See also

- [Progressive tax](../regras-eua/progressive-tax-bfde.md)
- [Tax basics](../regras-eua/tax-basics-b979.md)
- [Kiddie tax](../regras-eua/kiddie-tax-c6e3.md)

## References

## External links

- [Average vs. Marginal Tax Rates](https://www.youtube.com/watch?v=TwioWgWHkh4), a [YouTube](https://www.youtube.com/) video by the [Tax Foundation](https://www.taxfoundation.org/)
- [Tax rate - Wikipedia](https://en.wikipedia.org/wiki/Tax_rate)
- [Definitions from Google](https://www.google.com/search?hl=en&q=define:Marginal+tax+rate)

### Forum discussions

- [Important to know Marginal Tax Rate? Effective Tax Rate?](https://www.bogleheads.org/forum/viewtopic.php?t=49568)
  - Explains the importance of understanding the difference between *marginal* and *effective* tax rates.
- [Re: Effective Tax Rate \[How to Calculate?\]](https://www.bogleheads.org/forum/viewtopic.php?p=1641826)
- [Marginal tax rate: statutory 15%, effective 30%](https://www.bogleheads.org/forum/viewtopic.php?t=132597)
- [Seeking comment on proposed revisions to Marginal Tax Rate and Traditional v. Roth wiki articles](https://www.bogleheads.org/forum/viewtopic.php?t=281352)

[^1]: Kitces, [Why A Roth Conversion May Be A Bad Idea Even If Taxes Are Higher In The Future](https://www.kitces.com/blog/why-a-roth-conversion-may-be-a-bad-idea-even-if-taxes-are-higher-in-the-future/), kitces.com, August 20, 2014

[^2]: Reynolds, [Marginal Tax Rates](https://www.econlib.org/library/Enc/MarginalTaxRates.html), econlib

[^3]: Melendez, [Tax Rate vs. Marginal Tax Rate](https://finance.zacks.com/tax-rate-vs-marginal-tax-rate-3045.html), finance.zacks.com, March 9, 2019

[^4]: Pomerleau, [There are More Marginal Income Tax Rates than Advertised](https://taxfoundation.org/there-are-more-marginal-income-tax-rates-advertised), taxfoundation.org, April 2, 2015

[^5]: The Finance Buff, [What Is Your Marginal Tax Rate?](https://thefinancebuff.com/what-is-your-marginal-tax-rate.html), thefinancebuff.com, November 23, 2009

[^6]: [Average vs. Marginal Tax Rates](https://www.youtube.com/watch?v=TwioWgWHkh4), a [YouTube](https://www.youtube.com/) video by the [Tax Foundation](https://www.taxfoundation.org/)

[^7]: Since the income tax structure includes various types of income, deductions, exclusions, credits, and taxes that are not subject to the same treatment under tax laws, the marginal tax rate is not always apparent. See: [Individual Income Tax Rates and Shares, 2010](https://www.irs.gov/pub/irs-soi/13inwinbulratesshare.pdf), Statistics of Income Bulletin, Winter 2013, page 23 (printed), from the IRS.

[^8]: A "tax-bracket" is not formally defined, but inspection of US law shows the intended usage. Note that the term "rate bracket" is also used. From [26 U.S. Code § 1 - Tax imposed](https://www.law.cornell.edu/uscode/text/26/1?qt-us_code_tabs=0#qt-us_code_tabs):

    - \(f\) Phaseout of marriage penalty in *15-percent bracket*;
    - ...maximum dollar amounts for each *rate bracket*...
    - \(7\) Special rule for certain *brackets*

[^9]: Michael Kitces, [Understanding Marginal Tax Rate Vs Effective Tax Rate And When To Use Each](https://www.kitces.com/blog/understanding-marginal-tax-rate-vs-effective-tax-rate-and-when-to-use-each/), kitces.com, January 30, 2013

[^10]: [The MMM Case Study Spreadsheet](https://forum.mrmoneymustache.com/forum-information-faqs/case-study-spreadsheet-updates/), [The Mr. Money Mustache Community](https://forum.mrmoneymustache.com/index.php), viewed May 10, 2019.

[^11]:

[^12]: [An Average American Family Can Face +100% Marginal Tax Rates](https://www.corporatemonkeycpa.com/2018/04/21/highest-marginal-tax-rate-in-america/), Corporate Monkey, CPA, April 21, 2018
