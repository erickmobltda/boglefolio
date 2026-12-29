---
titulo: "Bond yield"
fonte: "https://www.bogleheads.org/wiki/Bond_yield"
revisado_em: "2026-05-26"
licenca: "CC BY-SA 4.0"
categorias: ["bonds", "financial theory"]
---

# Bond yield

**Bond yield** shows how to calculate several common types of bond yield.

**Aviso (notice):** This article builds on principles from [Bond pricing](../geral/bond-pricing-e671.md) to show how bond yields are calculated. It does not discuss why yields change, nor should it be used to predict future performance. Please consult the forum for guidance.

Microsoft Excel was used for this article. However, [LibreOffice Calc](https://www.libreoffice.org/discover/calc/) will work equally well and is a free application that is supported on several operating systems. LibreOffice financial functions are very similar to Microsoft's functions.[^1]

Excel formulas are shown where applicable. All examples are available for download at the bottom of [this page](#External_links "wikilink").

## Current yield

The current yield formula is:

  
{\| style="border:1px solid darkgray;"

\|align="left" \|Current Yield = Annual dollar coupon interest / Price \|}

This formula does not take into account gains or losses if the bond was purchased at a discount or premium.[^2][^3][^4]

For example: An 18-year, \$1,000 par value, 6% coupon bond selling for \$700.89 has a current yield of:

  
{\| style="border:1px solid darkgray;"

\|align="left" \|8.56% = \$1,000 × 6% / \$700.89 \|}

## Yield to maturity

The yield to maturity is calculated using a sum of the present value of the cash flows - the same way as [pricing a bond](../geral/bond-pricing-e671.md). For a semiannual payment bond, this is shown mathematically as:

  
{\| style="border:1px solid darkgray;"

\|align="left" \|p = c/(1 + y)¹ + c/(1 + y)² + c/(1 + y)³ + ... + c/(1 + y)^(n) + M/(1 + y)^(n) \|- \|align="left" \| = c(1 - (1 + y)^(-n)) / y + M/(1 + y)^(n) \|}

where

  
p = Price

c = Semiannual coupon payment

y = Yield to Maturity / 2

n = Number of periods (number of years x 2)

M = Maturity value

Solving for y requires an iterative approach, it can't be done analytically. This is not a problem, as Excel has built-in financial formulas which solve this equation internally.[^5]

Yield to maturity considers not only the current coupon income, but any capital gain or loss realized *by holding the bond to maturity*.

### Yield to maturity on the coupon date

In a similar manner to [bond prices](../geral/bond-pricing-e671.md), the RATE() function is used to calculate the yield to maturity for transactions that fall exactly on coupon dates. Consider the [wiki example](../geral/bonds-advanced-topics-e757.md): A bond has a \$10,000 face value and pays \$500 annually until maturity, then pays back the \$10,000 principal. If the bond price drops to \$9,653 four years before maturity, the yield to maturity is 6.0%:

  
  
{\| style="margin:1em auto 1em auto;" cellpadding= "3" border="1" style="border:1px solid gray; border-collapse: collapse;"

\| align = "right"\|Maturity: \|\|\$10,000.00 \|\| \|- \| align = "right"\|Coupon rate: \|align = "right"\|\$500.00 \|\| \|- \| align = "right"\|Frequency: \|align = "right"\|annual \|\| \|- \| align = "right"\|Purchase price: \|align = "right"\|\$9,653.00 \|\| \|- \| align = "right"\|Number of periods: \|align = "right"\|4 \|\| \|- \| align = "right"\|**Yield to maturity:** \|align = "right"\|**6.0%** \|\|=RATE(4,500,-9653,10000,0) \|}

### Zero coupon bonds

[Zero-coupon bonds](../geral/zero-coupon-bond-534f.md) have a single cash flow at maturity.

For example, a 15-year zero-coupon bond selling for \$274.78 with a maturity value of \$1,000 has a yield to maturity of 8.80%: (Fabozzi, 1997, p. 77)

  
  
{\| style="margin:1em auto 1em auto;" cellpadding= "3" border="1" style="border:1px solid gray; border-collapse: collapse;"

\| align = "right"\|Maturity: \|\|\$1,000.00 \|\| \|- \| align = "right"\|Frequency: \|align = "right"\|semiannual \|\| \|- \| align = "right"\|Purchase price: \|align = "right"\|\$274.78 \|\| \|- \| align = "right"\|Number of periods: \|align = "right"\|30 \|\|=2\*15 \|- \| align = "right"\|**Yield to maturity:** \|align = "right"\|**8.80%** \|\|=RATE(2\*15,0,-274.78,1000,0)\*2 \|}

The formula is consistent with coupon bearing bonds: Use a semiannual compounding period (N\*2), the yield to maturity is an annual rate.

### Yield to maturity in-between coupon dates

The concepts used for purchase and sales (settlement) dates in-between coupon dates are similar to [pricing bonds](../geral/bond-pricing-e671.md).

- Use the [dirty (quoted)](../geral/bond-pricing-e671.md) price
- YIELD() uses [clean price](../geral/bond-pricing-e671.md) as an argument.[^6][^7]

**Aviso (notice):** Do not use Excel's compound interest rate financial functions, such as *present value* PV(), for any time other than the exact coupon date. The interest in-between coupon payments is *simple interest* (not compounded). Using these formulas will always result in an error. Always use the PRICE() or YIELD() functions, which are intended for bonds.[^8]

For example: A corporate 10% coupon bond maturing on March 1, 2003 has a dirty price of \$118.778. With a settlement date of July 17, 1997, the yield to maturity is 6.747%: (Fabozzi, 1997, p. 78)

  
  
{\| style="margin:1em auto 1em auto;" cellpadding= "3" border="1" style="border:1px solid gray; border-collapse: collapse;"

\| align = "right"\|Settlement Date: \|align = "right"\|7/17/1997 \|\|B11 \|- \| align = "right"\|Maturity date: \|align = "right"\|3/1/2003 \|\|B12 \|- \| align = "right"\|Frequency: \|align = "right"\|2 \|\|semiannual \|- \| align = "right"\|Day convention (basis): \|align = "right"\|0 \|\| 30/360 \|- \| align = "right"\|Coupon rate: \|align = "right"\|10.000% \|\|B15 \|- \| align = "right"\|Coupon days accrued: \|align = "right"\|136 \|\|=COUPDAYBS(B11,B12,B13,B14) Cell B16 \|- \| align = "right"\|Number of days in period: \|align = "right"\|180 \|\|=COUPDAYS(B11,B12,B13,B14) Cell B17 \|- \| align = "right"\|Quoted dirty price: \|align = "right"\|\$118.7780 \|\| \|- \| align = "right"\|Accrued interest: \|align = "right"\|3.777778 \|\|=B15\*100/2\*B16/B17 \|- \| align = "right"\|Clean price: \|align = "right"\|\$115.000222 \|\|=B18-B19 (Cell B20) \|- \| align = "right"\|**Yield to maturity:** \|align = "right"\|**6.747%** \|\|=YIELD(B11,B12,B15,B20,100,B13,B14) annual \|}

## Coupon rate, current yield, and yield to maturity relationships

The same relationships apply for yield to maturity as for [pricing a bond](../geral/bond-pricing-e671.md). (Fabozzi, 1997, p. 78)

- Selling at par: Yield to Maturity equals the Coupon rate
- Selling at discount: Yield to Maturity is greater than the Coupon rate
- Selling at premium: Yield to Maturity is less than the Coupon rate

## Comparing bond yields

Due to the varying frequencies of coupon payments and [day count conventions](../geral/bond-pricing-e671.md) (the number of days in a year), it's important to convert the yield to a common basis when comparing different bonds. These conversions are straightforward. However, combining both compounding period and day count conversions may not be obvious.[^9]

### Bond equivalent yield

Similar to [Comparing investments](../geral/comparing-investments-5b4a.md), calculation of annual yield is an exponential formula. For a semiannual payment bond:

  
{\| style="border:1px solid darkgray;"

\|align="left" \|Effective annual yield = (1 + y)² - 1 \|} where

  
y = semiannual interest rate

Instead of using the above formula, the convention is to double the semiannual yield. Calculating the yield to maturity by doubling the semiannual yield is called the *Bond Equivalent Yield (BEY)*. (Fabozzi, 1997, p. 79) For periods less than 365 days, most developed countries use simple interest.[^10][^11]

#### Other yield comparisons

To compare other securities, refer to [How To Compare Yields On Different Bonds](https://www.investopedia.com/articles/bonds/08/bond-yield-convention-conversion.asp) for:

- T-Bills (which are sold on a discount basis), Treasury Notes and Bonds
- Securities which use a 360 days/year convention vs. 365 days/year convention
- Understanding why Bond Equivalent Yield should not be used for comparing longer maturity bonds - use Semiannual Bond Basis (SABB)
- Understanding the differences between APR (Annual Percentage Rate) and APY (Annual Percentage Yield)
- (Comparison of Bank CDs)

## Notes

## See also

- [Bond pricing](../geral/bond-pricing-e671.md)
- [Comparing investments](../geral/comparing-investments-5b4a.md)
- [Zero-coupon bond](../geral/zero-coupon-bond-534f.md)
- [Bond basics](../geral/bond-basics-fe47.md)
- [Bonds: advanced topics](../geral/bonds-advanced-topics-e757.md)

## References

## External links

- [Frank J. Fabozzi](../geral/frank-j-fabozzi-6e13.md), *Fixed Income Mathematics, Analytical & Statistical Techniques*, [3rd edition](https://www.bogleheads.org/wiki/Special%3ABookSources/978-0786311217). Also available: [4th edition](https://www.bogleheads.org/wiki/Special%3ABookSources/978-0071460736).
- [Microsoft Excel Financial Functions](https://office.microsoft.com/en-us/excel/CH100645371033.aspx), enable browser cookies to view
- [Bond Yield Calculation Using Microsoft Excel](https://www.tvmcalcs.com/calculators/apps/excel_bond_yields), from <https://www.tvmcalcs.com/>
- [Advanced Bond Concepts: Yield and Bond Price](https://www.investopedia.com/university/advancedbond/advancedbond3.asp), on Investopedia
- [How To Compare Yields On Different Bonds](https://www.investopedia.com/articles/bonds/08/bond-yield-convention-conversion.asp), on Investopedia
- Download the Excel file used for this article (Google Docs): [Bond Yield.xls](https://docs.google.com/fileview?id=0B8VSNcUR-B6IYmYyMzAwYmItZTFiYS00ZjliLWI0YzMtN2E2NDI2OTg0ZjM5&hl=en)
  - No account required. Contains MS Excel in Office 2003 compatible format.
- [New in wiki - Bond Yield, Looking for feedback](https://www.bogleheads.org/forum/viewtopic.php?t=53793)
- [So do we care more about change in bond price or bond yield?](https://www.bogleheads.org/forum/viewtopic.php?t=147994)

[^1]: [LibreOffice Calc Financial functions](https://help.libreoffice.org/Calc/Financial_Functions_Part_One). For example PV(rate; numperiods; payment; futurevalue; type) is identical.

[^2]: Frank J. Fabozzi, *Fixed Income Mathematics, Analytical & Statistical Techniques*, McGraw-Hill, 1997

[^3]: There are no spreadsheet programs used in this book; the examples are used to verify results from Excel.

[^4]: [Advanced Bond Concepts: Yield and Bond Price](https://www.investopedia.com/university/advancedbond/advancedbond3.asp), Investopedia

[^5]: Financial functions need the Analysis Toolpak add-in for Excel 2003, but are already built-in for Excel 2007.

[^6]: Suresh M. Sundaresan, *Fixed Income Markets and Their Derivatives*

[^7]: The Excel file at the bottom of [this page](#External_Links "wikilink") contains an example showing how YIELD() matches the sum of the present value of cash flows; that is, results match the dirty price by another method.

[^8]: [Bond Valuation Using Microsoft Excel](https://www.tvmcalcs.com/calculators/apps/excel_bond_valuation)

[^9]: [How To Compare Yields On Different Bonds](https://www.investopedia.com/articles/bonds/08/bond-yield-convention-conversion.asp), on Investopedia

[^10]: [New in wiki - Bond Yield, Looking for feedback](https://www.bogleheads.org/forum/viewtopic.php?p=714793).

[^11]: [Bond Equivalent Yield - BEY](https://www.investopedia.com/terms/b/bey.asp), Investopedia (Shown as a simple interest equation.)
