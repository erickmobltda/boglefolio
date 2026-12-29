---
titulo: "Percentage gain and loss"
fonte: "https://www.bogleheads.org/wiki/Percentage_gain_and_loss"
revisado_em: "2026-10-19"
licenca: "CC BY-SA 4.0"
categorias: ["financial theory", "getting started"]
---

# Percentage gain and loss

When an investment changes value, the dollar amount needed to return to its initial (starting) value is the same as the dollar amount of the change - but opposite in sign. But when expressed as a **Percentage gain and loss**, the percentage gained will be different from the percentage lost. This is because the same dollar amount is expressed as a percentage of two different starting amounts.

**Aviso (notice):** Percentages can be misleading if not combined correctly. For example, will a market loss of 10% followed by a gain of 10% get you back to the same point? This article explains why the answer is "No".

## Overview

The formula is expressed as a change from the initial value to the final value.

  

`   \text{Percentage change} = \frac{(\text{Final value} - \text{Initial value})}{\text{Initial value}} \times 100%`  
` `

The impact of percentage changes on the value of a \$1,000 investment is listed in Table 1 below.

| If the value changes by''' |              |
|----------------------------|--------------|
| Percent                    | Gain or loss |
| -100%                      | Loss         |
| -90%                       | Loss         |
| -80%                       | Loss         |
| -70%                       | Loss         |
| -60%                       | Loss         |
| -50%                       | Loss         |
| -40%                       | Loss         |
| -30%                       | Loss         |
| -20%                       | Loss         |
| -10%                       | Loss         |
| 0%                         | No change    |
| 10%                        | Gain         |
| 20%                        | Gain         |
| 30%                        | Gain         |
| 40%                        | Gain         |
| 50%                        | Gain         |
| 60%                        | Gain         |
| 70%                        | Gain         |
| 80%                        | Gain         |
| 90%                        | Gain         |
| 100%                       | Gain         |

Table 1. Percentage of gain or loss  
\$1,000 initial investment

- With a loss of 10%, you need a gain of about 11% to recover. (A market correction)[^1]
- With a loss of 20%, you need a gain of 25% to recover. (A bear market)
- With a loss of 30%, you need a gain of about 43% to recover.
- With a loss of 40%, you need a gain of about 67% to recover.
- With a loss of 50%, you need a gain of 100% to recover. (That is, if you lose half your money you need to double what you have left to get back to even.)
- With a loss of 100%, you are starting over from zero. And remember, anything multiplied by zero is still zero.

Here is the same equation shown as a graph. Showing gains and losses in percentages alone does not need the actual value of the investment.

|     |
|-----|
|     |

**Figure 1. Percentage gain and loss**

After a percentage loss, the plot shows that you always need a larger percentage increase to come back to the same value.[^2]

A simple example shows this.[^3]

  
\$1,000 = starting value

\$ 900 = \$1,000 - (10% of \$1,000), a drop of 10%

\$ 990 = \$ 900 + (10% of \$900), followed by a gain of 10%

The ending value of \$990 is less than the starting value of \$1,000.

## A different perspective

Here is another way to express the same idea.[^4][^5] You have an initial investment of \$1,000. At the end of the first year, your investment goes down by 10%. Your investment then grows by 10% at the end of the second year.

- Starting value = \$1,000
- First year return = -10% = -0.10
- Second year return = +10% = +0.10

At the end of the first year, you will have:[^6]

  
\$900 = \$1,000 + (\$1,000 × (-0.10)) = Starting value + (investment return)

We rearrange the formula to look like this:

  
\$900 = (\$1,000 × 1) + (\$1,000 × (-0.10))

\$900 = \$1,000 × (1 + (-0.10))

The value at the end of the second year is calculated in the same way:

  
\$990 = (Starting value at the end of year 1) × (1 + 0.10)

\$990 = \$1,000 × (1 + (-0.10)) × (1 + 0.10)

If we only wanted to know the percentage change from the initial investment to the end of the second year, the equation would look like this:[^7]

  
Starting value × (1 + P3) = Starting value × (1 + P1) × (1 + P2)

where:

- P1 is the first year return
- P2 is the second year return
- P3 is the return over the 2 year period

We want to find P3. Since the starting value is common to both sides, it can be dropped.

  
(1 + P3) = (1 + P1) × (1 + P2)

P3 = ((1 + P1) × (1 + P2)) - 1

In this example:

  
P3 = ((1 + P1) × (1 + P2)) - 1

-0.01 = ((1 + (-.10)) × (1 + 0.10)) - 1

To say this another way, your investment returned -0.01 (a loss of 1%) over 2 years.

This means that you have ended up with 1% less than what you have started with. This is the same result as shown in Table 1 above. A 10% loss requires an 11% gain to break even.

Adding a 10% loss followed by 10% gain results in no change (breaking even, or 0% = -10% + 10%), which is not correct. This is why percentages cannot be added.

## Summary

There are three key points:

- Percentages are a ratio, which can only use multiplication (or division)
- The period over which you measure performance matters.
- When measuring performance, you do not need the actual value of the investment. This allows an "apples-to-apples" comparison of different investments.

## Spreadsheet

There is a spreadsheet on Google Drive.

[TABLE]

Spreadsheets are also available on Google Drive for [Microsoft Excel](https://drive.google.com/file/d/0B8VSNcUR-B6IeUZwZUY1V3lXUDA/view) and [LibreOffice Calc](https://drive.google.com/file/d/0B8VSNcUR-B6IYUF0WXl0MFkySEE/view).[^8] These versions contain the chart used in Figure 1.

Each spreadsheet contains a worksheet for calculating *centinepers* described in the Appendix [below](#Appendix:_Other_units "wikilink").[^9]

## Appendix: Other units

**Aviso (notice):** This section is intended for those familiar with logarithms and is not necessary for understanding the concepts presented in the previous sections.

*Ver tambem: [Wikipedia:neper#Applications](https://www.bogleheads.org/wiki/Wikipedia%3Aneper)*

Change in a quantity can also be expressed logarithmically. Multiplication and division operations (ratios) become addition and subtraction of logarithms.

The [neper](https://www.bogleheads.org/wiki/Wikipedia%3Aneper) (Np) is a unit of logarithmic change. One property of the natural logarithm is that small changes in value very closely approximate *percentage change*.[^10][^11]

Normalization with a factor of 100, as done for *percent*, yields the derived unit **centineper** (cNp), which aligns with the definition for percentage change for very small changes:[^12]

$$D_{cNp} = 100 \cdot \ln\frac{V_2}{V_1} \approx 100 \cdot \frac{V_2 - V_1}{V_1} = \text{Percentage change} \text{ when }\left | \frac{V_2 - V_1}{V_1} \right | << 1$$

An *X* cNp change in a quantity following a −*X* cNp change returns that quantity to its original value. For example, if an investment return doubles, this corresponds to a 69.3 cNp change (an increase). When it halves again, it is a −69.3 cNp change (a decrease).[^13]

Logarithms are also used for compounding (an investment's return) and to display economic data directly as percentage change.[^14]

## Notes

## See also

- [Risk tolerance](../geral/risk-tolerance-88a2.md)
- [Comparing investments](../geral/comparing-investments-5b4a.md)
- [Rate of return](../meta/using-a-spreadsheet-to-maintain-a-portfolio-3fe9.md) (How to calculate return when money is added to or withdrawn from an investment)
- [Variance drain](../geral/variance-drain-c747.md) (For experienced investors)

## References

## External links

- [\[Wiki\] - Percentage Gain and Loss (for new investors)](https://www.bogleheads.org/forum/viewtopic.php?t=220403)

[^1]: [Re: \[Wiki\] - Percentage Gain and Loss (for new investors)](https://www.bogleheads.org/forum/viewtopic.php?p=3410168), by forum member Peter Foley.

[^2]: It is also true that a percentage gain will require a smaller percentage decrease to return to the same value.

[^3]: [Re: \[Wiki\] - Percentage Gain and Loss (for new investors)](https://www.bogleheads.org/forum/viewtopic.php?p=3413532), by forum member TD2626.

[^4]: [Re: \[Wiki\] - Percentage Gain and Loss (for new investors)](https://www.bogleheads.org/forum/viewtopic.php?p=3411882), by forum member livesoft.

[^5]: [Re: \[Wiki\] - Percentage Gain and Loss (for new investors)](https://www.bogleheads.org/forum/viewtopic.php?p=3412336), follow-up post by forum member livesoft.

[^6]: [Compound Interest](https://www.mathsisfun.com/money/compound-interest.html), mathisfun.com

[^7]: Multiplication of the terms "(1 + P1) × (1 + P2)" is known as *compounding*, meaning that you are reinvesting the proceeds of your investment. No money is added to or withdrawn from your investment. See: [Compounding Interest: Formulas and Examples](https://www.investopedia.com/terms/c/compounding.asp), on Investopedia, viewed August 25, 2023.  
    For example, "Compound interest" is the term used for the investment return of a bank [CD](../geral/certificate-of-deposit-d011.md). The interest paid every year is added to the value of the CD. All of the reinvested interest is paid to you when the CD matures.

[^8]: The [LibreOffice Calc](https://www.libreoffice.org/discover/libreoffice/) version corrects a compatibility issue with the Microsoft Excel chart. The chart will not display in Google Drive, but is present in the downloaded file.

[^9]: [Re: \[Wiki\] - Percentage Gain and Loss (for new investors)](https://www.bogleheads.org/forum/viewtopic.php?p=3413550), based on tables supplied by forum member \#Cruncher.

[^10]: [Relative change and difference](https://en.wikipedia.org/wiki/Relative_change_and_difference#Other_change_units), Wikipedia

[^11]: Robert F. Nau, [The logarithm transformation](https://people.duke.edu/~rnau/411log.htm), Duke University: The Fuqua School of Business

[^12]:

[^13]:

[^14]: [Use of logarithms in economics](https://econbrowser.com/archives/2014/02/use-of-logarithms-in-economics), Econbrowser
