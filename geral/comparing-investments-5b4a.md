---
titulo: "Comparing investments"
fonte: "https://www.bogleheads.org/wiki/Comparing_investments"
revisado_em: "2026-09-19"
licenca: "CC BY-SA 4.0"
categorias: ["financial theory"]
---

# Comparing investments

**Comparing investments** shows you how to compare the *past performance* of two investments. The page includes solutions so that you can duplicate the results with a spreadsheet.

There are many online financial calculators that do exactly what this article describes. However, if you use one you are placing full confidence that the math behind the online calculator (1) is accurate and (2) uses the assumptions you expect. There should be no surprises, especially when finances are involved. Having your own spreadsheet clearly defines the situation. You can easily run what-if scenarios, especially because you can manipulate the data to see trends with a simple chart.

**Aviso (notice):** Past performance is no guarantee of future performance. It is your responsibility to interpret the results. If you have any questions, please do not hesitate to ask in the [forum](https://www.bogleheads.org/forum/index.php) for guidance.

This article uses Microsoft Excel. However, [LibreOffice Calc](https://www.libreoffice.org/discover/calc/) or [Open Office Calc](https://www.openoffice.org/product/calc.html) will work equally well and are free applications supported on several operating systems. Financial functions are very similar to Microsoft's functions.[^1]

Copy the formulas from the example tables below and paste into a spreadsheet. Alternatively, you can download the examples and graphs at the bottom of [this page](https://www.bogleheads.org/wiki/%3A).

## Present value

To evaluate a financial investment, prices are referenced as if the money is invested *today*. The amount of money that must be invested *today* is called *present value*. Using the same point in time allows comparison between different financial instruments, that is, an "apples-to-apples" comparison.

The equation for Present Value can be expressed as:[^2]

  
{\| style="border:1px solid darkgray;"

\|align="left" \|**PV = FV × 1 / (1 + i)^(N)** -or- **PV = FV × (1 + i)^(-N)** \|} where

  
*PV* is the present value (amount of money today)

*FV* is the future value (amount of money at some point in the future)

*i* is the interest rate

*N* is the number of periods

The graph below shows the general idea. The slope of the line depends on the interest rate (i) and the number of payments (N).

  
  
{\| style="margin:1em auto 1em auto;" cellpadding= "3" border="1" style="border:1px solid black; border-collapse: collapse;"

\|+**Equate future prices to the present** \|\| \|}

### Fundamental property \#1

The first important property of *present value* is that the higher the interest rate (or discount rate[^3]), the lower the present price.[^4][^5]

The higher the interest rate, the less that you have to invest today to achieve the same value in the future.

  
  
{\| style="margin:1em auto 1em auto;" cellpadding= "3" border="1" style="border:1px solid black; border-collapse: collapse;"

\|+**Increasing the interest rate lowers the price.** \|\| \|}

### Fundamental property \#2

The second important property of *present value* is that for a given interest rate (or discount rate), the further into the future you receive the investment, the lower the present value. (Fabozzi, 1997, p. 22)

Longer term investments have more time for the interest to accumulate, meaning that you need to invest fewer dollars.

  
  
{\| style="margin:1em auto 1em auto;" cellpadding= "3" border="1" style="border:1px solid black; border-collapse: collapse;"

\|+**The longer the investment time, the lower the price.** \|\| \|}

## How to compare investments

Every financial calculation involves certain basic elements; but the terminology used to refer to these elements typically differs among the various segments of the business and financial communities. All you need to do is identify the basic elements of the problem, and then structure the problem so that it will be readily apparent what quantities you should enter into Excel and what quantity you want to solve for.[^6]

The process is basically:

1.  Sum the individual cash flows (every payment and any final value) in today's price for each investment.
2.  Compare the prices.

Use a cash flow diagram to help setup the problem and identify what is needed. Then, use Excel to bring the future cash flows back to today's price (present value).

An investment that consists of equal payments is referred to as an *annuity*.[^7] Investments with *unequal* payments need to use different Excel functions (NPV and IRR) and are discussed [below](https://www.bogleheads.org/wiki/%3A).

### Cash flow diagrams

> Any financial problem can be solved by:
>
> 1.  Drawing the cash flow diagram
> 2.  Defining the problem in terms of 4 financial variables
> 3.  Using Excel to solve for the 5th (unknown) variable.
>
> Excel provides a function for each variable:
>
> - PV - use PV()
> - FV - use FV()
> - PMT - use PMT()
> - N - use NPER()
> - I - use RATE()

A cash flow diagram is a graphical representation of the timing and direction of financial transactions. The diagram begins with a horizontal line, called a time line. It represents the duration of a financial problem, and is divided into compounding periods.

Vertical arrows depict the exchange of money in a problem. An arrow pointing up from the point in the time line when the transaction occurs represents money you receive is represented by; an arrow pointing down represents money you pay out.

  
  
{\| style="margin:1em auto 1em auto;" cellpadding= "3" border="1" style="border:1px solid black; border-collapse: collapse;"

\|+**Cash flow diagram** \|\| \|}

Solving the problem is now basically a matter of entering the quantities identified in the cash flow diagram into Excel.

Every completed cash flow diagram must include at least one cash flow in each direction. Note that cash flows corresponding to the accrual of interest are not represented by arrows in the cash flow diagram.[^8]

Complicated problems may mean you have to decompose them into several simpler cash flows. The total cash flow is always equal to the sum of the individual cash flows. This principle holds true for all investments. As long as the cash flow diagram is drawn correctly, the problem can be solved.[^9]

### Sign convention

Financial functions use a standard sign convention to indicate the direction of [cash flow](https://www.bogleheads.org/wiki/%3A).[^10]

- A positive sign is used for money that flows into our hand.
- A negative sign is used for money that flows out of our hand.

Whether a cash flow is an inflow (+) or outflow (-) depends on your perspective. For example, money paid on a loan (outflow) is negative.[^11]

Note:

- One wrong sign will change the computed results and give an incorrect answer.
- If you consistently change all signs in the problem, you switch roles (for example, switching from being the borrower to being the lender)
- In all problems, both signs must be used. Sometimes the other sign is in the answer.

### Financial variables

There are five financial variables.[^12]

1.  **PV**: The first unequal money in or out of the cash flow diagram is the Present Value.
2.  **FV**: The last unequal money in or out of the cash flow diagram is the Future Value.
3.  **PMT**: A fixed amount received in each period is the Payment.
4.  **N**: Number of periods.
5.  **I**: Interest rate per compounding period.

*N* and *I* must be expressed in the same terms. If N is years, then I must be expressed in years. If N is months, then I must be expressed in months.

#### Type

When working with periodic payments, it is important to know whether the payment is due at the beginning or end of a compounding period. To accommodate the payment due dates, spreadsheet functions include a parameter known as *Type*, defined as:

- 0 or omitted: Payments are due at the end of the period (payment in arrears, or *ordinary annuity*)
- 1: Payments are due at the beginning of a compounding period (payment in advance, or *annuity due*)

Calculations involving payments in advance give different results from calculations involving payments in arrears.

  
  
{\| style="margin:1em auto 1em auto;" cellpadding= "3" border="1" style="border:1px solid black; border-collapse: collapse;"

\|+**Cash flow diagram** \|\| \|}

## Comparing interest rates

  
  
{\| style="margin:1em auto 1em auto;" cellpadding= "3" border="1" style="border:1px solid black; border-collapse: collapse;"

\|+**Compare the offered price to the present value.** \|\| \|}

### Example 1

An investing opportunity offers to pay \$500 at the end of each year for the next 20 years. At the end of 20 years, the value of this investment is zero, it can not be sold.

For example: You loan your friend some money. In 20 years when the debt is repaid, its value is zero.

The purchase price of this opportunity is \$5,300.

If the investor wants a 5.5% interest rate, is this a good investment? (Fabozzi, 1997, p. 25)[^13]

The cash flow diagram looks like this:

  
  
{\| style="margin:1em auto 1em auto;" cellpadding= "3" border="1" style="border:1px solid black; border-collapse: collapse;"

\|+**Cash flow diagram** \|\| \|}

- I = 5.5 (this is the APY)
- N = 20 (each period is one year)
- PMT = 500 (sign is positive because money flows into our hand)
- FV = 0 (there is no last period unequal amount received)
- Type = 0 (end of period payments)
- PV = (solve for this)

*With Excel:*

  
  
{\| style="margin:1em auto 1em auto;" cellpadding= "3" border="1" style="border:1px solid black; border-collapse: collapse;"

\|align = "center"\|**Present value** \|align = "center"\|**Excel formula** \|- \|align = "center" style="color:red"\|(\$5,975.19) \|align = "center"\|=PV(5.5%,20,+500) \|}

The PV of this investment is \$5,975.19. The sign is negative because we should pay (money out of our hand) this much today to buy this investment. Forgetting the sign, this investment is worth \$5,975.19.

Since we can buy an investment worth \$5,975.19 for only \$5,300, it is a good investment.

### Example 2

An investing opportunity offers to pay \$100 per year for the next 5 years and an additional \$1,000 at the end of 5 years. The purchase price is \$1,243.83.

If the investor wants a 6.25% interest rate, is this a good investment? (Fabozzi, 1997, p. 24)[^14]

  
  
{\| style="margin:1em auto 1em auto;" cellpadding= "3" border="1" style="border:1px solid black; border-collapse: collapse;"

\|+**Cash flow diagram** \|\| \|}

This example has two cash flows. You could draw it either in a single diagram or as two separate cash flows - one for the periodic payments and one for the final payment. The sum of the two cash flows is identical to the original solution. [Example 6](https://www.bogleheads.org/wiki/%3A) is a more comprehensive example which uses separate cash flows.

- I = 6.25 (this is the APY)
- N = 5 (each period is one year)
- PMT = 100 (sign is positive because money flows into our hand)
- FV = 1000 (sign is positive because money flows into our hand)
- Type = 0 (end of period payments)
- PV = (solve for this)

*Excel (displayed):*

  
  
{\| style="margin:1em auto 1em auto;" cellpadding= "3" border="1" style="border:1px solid black; border-collapse: collapse;"

\| \|  \|align = "center"\|**Present value  
column D** \|align = "center"\|**Present value  
(combined)** \|- \|align = "center"\|**Row 8** \|align = "right"\|(\$418.39) \|align = "center"\|  \|- \|align = "center"\|**Row 9** \|align = "right"\|(\$738.51) \|align = "center"\|  \|- \|align = "right"\|**Sum:** \|align = "right"\|(\$1,156.90) \|align = "right"\|(\$1,156.90) \|}

*Excel formulas:*

  
  
{\| style="margin:1em auto 1em auto;" cellpadding= "3" border="1" style="border:1px solid black; border-collapse: collapse;"

\|\|  \|align = "center" \|**Present value  
column D** \|align = "center" \|**Present value  
(combined)** \|- \|align = "center"\|**Row 8** \|=PV(6.25%,5,100,0,0) \|  \|- \|align = "center"\|**Row 9** \|=PV(6.25%,5,0,1000,0) \|  \|- \|align = "right"\|**Sum:** \|=SUM(D8:D9) \|align = "center"\|=PV(6.25%,5,100,1000,0) \|}

Excel's PV function lets you enter the future value along with the payment. You could solve this problem either as two separate entries (sum individual cash flows, column on left) or a single equation (column on right). In either case, the result is identical. It all depends on how you set up the cash flow diagram.

The PV of this investment is \$1,156.90. Remember the negative sign only tells us that the money flows out of our hand to buy it, nothing more. Ignore the sign, this investment is worth \$1,156.90.

As the investment is worth less than the purchase price (\$1,156.90 is less than \$1,243.83), this is not a good investment.

### Example 3

Would you like to receive \$15,000 today or \$18,000 in four years?

The answer depends on the interest rate. If you can find an investment with good interest rate, it will be better to take the \$15,000 today. How do you find the interest rate to invest \$15,000 today?

Use a starting guess of 4%. The present value of \$18,000 received four years from now is \$15,386.48. Since the present value is higher than \$15,000 (receiving \$386.48 more) it is still better to receive \$18,000 in four years.[^15]

*With Excel:*

  
  
{\| style="margin:1em auto 1em auto;" cellpadding= "3" border="1" style="border:1px solid black; border-collapse: collapse;"

\| align = "center"\|**Present value** \| align = "center"\|**Excel formula** \|- \|align = "center"\|\$15,386.48 \|align = "center"\|=PV(4%,4,0,-18000) \|}

Now, let Excel remove the guess work and find where it would be more beneficial to receive the \$15,000 now.

Use the *Goal Seek* function (see Excel help for details) to set the value of Cell F13 to zero by adjusting Cell C13.

*Excel (displayed):*

  
  
{\| style="margin:1em auto 1em auto;" cellpadding= "3" border="1" style="border:1px solid black; border-collapse: collapse;"

\| align = "center"\|Rate \| align = "center"\|PV \| align = "center"\|Purchase Price \| align = "center"\|Difference \|- \|4.0% \|\$15,386.48 \|\$15,000.00 \|\$386.48 \|- \|**4.7%** \|\$15,000.00 \|\$15,000.00 \|**\$0.00** \|}

*Excel formulas:*

  
  
{\| style="margin:1em auto 1em auto;" cellpadding= "3" border="1" style="border:1px solid black; border-collapse: collapse;"

\| align = "center"\|  \| align = "center"\|**Rate  
(column C)** \| align = "center"\|**PV  
(column D)** \| align = "center"\|**Purchase price  
(column E)** \| align = "center"\|**Difference  
(column F)** \|- \|**Row 12** \| align = "right"\|0.04 \|=PV(C12,4,0,-18000) \| align = "center"\|15000 \|=D12-E12 \|- \|**Row 13** \| align = "right"\|**0.0466** \|=PV(C13,4,0,-18000) \| align = "center"\|15000 \|**=D13-E13** \|}

If you can get more than 4.7% for your investment now, take the \$15,000.

## Comparing interest rates and maturity dates

  
  
{\| style="margin:1em auto 1em auto;" cellpadding= "3" border="1" style="border:1px solid black; border-collapse: collapse;"

\|+**Compare with different interest rates and maturity dates.** \|\| \|}

### Example 4

Which is better: \$140,000 paid over the next 36 months or \$160,000 paid over the next 60 months? Clearly \$160,000 is better than \$140,000 but what is the interest rate on the deferred funds to get the additional \$20,000?[^16]

Phrased differently, what is the interest rate for the first investment (36 months) to match the 60 month investment (\$160,000)?

The interest rate where it would be worthwhile to take the \$140,000 in 36 months is 14.90%.

How:

Find the interest rate where the present value of both investments are equal. In other words, make the present value of the two investments in the figure above equal height by adjusting the interest rate (ignore the FV height difference, the graph is easier to read this way). Adjust the interest rate for both investments simultaneously to find where the arrows align.

Let Excel do the work. Use the *Goal Seek* function (see Excel help for details) to set the value of Cell P11 to zero by adjusting Cell K11.

*Displayed values:*

  
  
{\| style="margin:1em auto 1em auto;" cellpadding= "3" border="1" style="border:1px solid black; border-collapse: collapse;"

\| align = "center"\|**Effective  
annual yield** \| align = "center"\|**Nominal  
interest rate** \| align = "center"\|**Monthly  
interest rate** \| align = "center"\|**36 month investment** \| align = "center"\|**60 month investment** \| align = "center"\|**Difference** \|- \|align = "right"\|15.96% \|align = "right"\|14.90% \|align = "right"\|1.24% \| align = "center"\|\$112,346.88 \| align = "center"\|\$112,346.88 \| align = "center"\|(\$0.00) \|}

*Cell Formulas:*

  
  
{\| style="margin:1em auto 1em auto;" cellpadding= "3" border="1" style="border:1px solid black; border-collapse: collapse;"

\| align = "center"\|  \| align = "center"\|**Effective  
annual yield  
(column K)** \| align = "center"\|**Nominal  
interest rate  
(column L)** \| align = "center"\|**Monthly  
interest rate  
(column M)** \| align = "center"\|**36 month investment  
(column N)** \| align = "center"\|**60 month investment  
(column O)** \| align = "center"\|**Difference  
(column P)** \|- \| align = "center"\|**Row 11** \|align = "right"\|0.15957 \|=NOMINAL(K11,12) \| align = "center"\|=L11/12 \| align = "center"\|=PV(M11,36,-140000/36) \| align = "center"\|=PV(M11,60,-160000/60) \| align = "center"\|=N11-O11 \|}

There is an important assumption that shows why you need to be careful. Nowhere does it say that the interest is an annual rate! This problem is stated in *months*, and the solution is a rate per *month*.[^17] That is how the PV() equation works. All time periods must be the same. If interpreted as annual rate, a significant error of 1.06% results.

There are two columns of interest here. *Effective Annual Yield* and *Nominal Interest Rate*, explained [below](https://www.bogleheads.org/wiki/%3A). The *Goal Seek* function was used to find the annual yield, which flows into the monthly rate.

## Comparing mortgages

Building on the above concepts, forum member jimb_fromATL has a comprehensive tutorial for calculating and comparing mortgages.

See: [Analytical solution for annual mortgage interest?](https://www.bogleheads.org/forum/viewtopic.php?p=1906212)

## Compounded interest rates

As shown in [Example 4](https://www.bogleheads.org/wiki/%3A), the time period and type of interest (compounded[^18] or simple) needs to be clearly defined. Use Excel to convert between an annual yield and the rate for the period of interest.

### APR versus APY

There are two ways of expressing compound interest. Although the results are identical, how the interest rates are presented has implications for borrowers and lenders.[^19] As defined below, Annual Percentage Rate (APR) is always a lower number than Annual Percentage Yield (APY).

- Lenders, such as banks or other institutions, will quote the higher APY to entice customers. For example, bank savings accounts are advertised using APY, as customers are looking for the highest rates.
- Borrowers looking for the lowest rates will be attracted to the lower APR. For example, mortgages and automobile loans use APR to entice borrowers with low rates.

To find the total interest paid over the life of a loan, use Excel's [CUMIPMT()](https://support.microsoft.com/en-us/office/cumipmt-function-61067bb0-9016-427d-b95b-1a752af0e606) function, not FV().

### Periodic interest rate

By definition, the periodic rate is the annual rate divided by the number of periods per year. So multiply the periodic rate by the number of periods per year to get the annual rate.[^20] For example, if we have an annual interest rate and want to find the semiannual interest rate, just divide the annual rate by 2.

To determine the APY from the APR or vice versa, first compute the *Periodic Interest Rate* using one of the first two formulas below; and then compute the other using one of the next two formulas.

  
{\|

\|style="border:1px solid darkgray; padding-left: 10px; padding-right: 10px;" \| Period Interest Rate = APR / N  
Period Interest Rate = (1 + APY)^((1 / N)) - 1  
  
APR = Period Interest Rate × N  
APY = (1 + Period Interest Rate)^(N) - 1  
  
Where:

  
APR = Annual Percentage Rate

APY = Annual Percentage Yield

N = number of compounding periods per year

    = 2 for semi-annual compounding, 4 for quarterly, 12 for monthly, 365 for daily

\|}

Note: Excel functions [RATE](https://www.bogleheads.org/wiki/%3A) and [IRR](https://www.bogleheads.org/wiki/%3A) return the *periodic rate*, while [XIRR](https://www.bogleheads.org/wiki/%3A) returns the *annualized yield*.[^21]

### Yield

Yield is defined as the return on an *investment*. It is computed by determining the *interest rate* that will make the present value of the cash flow from an investment equal to its price. This is shown mathematically as:

  
{\| style="border:1px solid darkgray;"

\|align="left" \|p = C₁/(1 + y) + C₂/(1 + y)² + C₃/(1 + y)³ + ... +C_(N)/(1 + y)^(N) \|}

where

  
p = Price

C_(t) = Cash flow in year *t*

y = Yield (interest rate used to determine the price of the investment)

N = Number of years

If the equation is confusing, just remember that *interest rate is used to determine the yield* of an investment. For example, [CDs](https://www.bogleheads.org/wiki/%3ACertificate_of_Deposit) often quote both the periodic interest rate and the effective annual yield. The higher interest rate is the effective annual yield.

The yield calculated above is also called the *internal rate of return*. (Fabozzi, 1997, p. 34)

### Approximating the interest rate

More often than not, monthly interest rates are obtained from the effective annual yield by simply dividing by the number of periods. For example, a monthly interest rate is usually taken as the annual rate / 12.

For typical interest rates, simple multiplication is often close enough to the [exponential equation](https://www.bogleheads.org/wiki/%3A). It produces the result with a lot less work if you do not have a calculator that can do exponential and logarithmic functions.

For example, 3% per year is 0.25% per month by division, and 0.246627% per month by the exponential formula - a difference of only 0.0034 percentage points.

Going the other way, 0.25% per month is 3% by multiplication or 3.041596% by exponential formula.

It is possible that using simple multiplication in certain contexts (such as monthly vs. annual interest rates) is traditional and dates back to the pre-calculator era.[^22]

#### Consequences of approximation errors

Be careful when approximating interest rates for large amounts of funds over long periods of time.

For example, a home mortgage is available for an annual interest rate of 12%. However, it is not clearly stated whether the rate is compounded yearly or monthly. The difference is only

  
{\| style="border:1px solid darkgray;"

\|align="left" \|0.0511 % per month = 1 % (12% / 12) - 0.949% (NOMINAL(0.12,12)/12) \|}

Compounding over 16 years results in an overpayment by the homeowner of several thousand dollars. For details, see [New in Wiki - Comparing Investments](https://www.bogleheads.org/forum/viewtopic.php?p=686899). The Excel file at the bottom of [this page](https://www.bogleheads.org/wiki/%3A) includes one suggested solution.

### Example 5

Show the monthly interest rates for a given effective annual yield. Conversely, show the effective annual yield for a monthly interest rate.

Displayed values:

  
  
{\| style="margin:1em auto 1em auto;" cellpadding= "3" border="1" style="border:1px solid black; border-collapse: collapse;"

\| width="10%"\|  \|align = "center" \|**Annual yield  
(column K)** \|align = "center" \|**Nominal monthly rate** \|align = "center" \|  \|align = "center" \|**Monthly rate  
(column N)** \|align = "center" \|**Effective annual yield** \|- \|align = "center"\|**Row 22** \|align = "right"\|10% \|align = "center"\|0.80% \|  \|align = "right"\|2.0% \|align = "center"\|26.82% \|- \|align = "center"\|**Row 23** \|align = "right"\|8% \|align = "center"\|0.64% \|  \|align = "right"\|1.5% \|align = "center"\|19.56% \|- \|align = "center"\|**Row 24** \|align = "right"\|6% \|align = "center"\|0.49% \|  \|align = "right"\|1.1% \|align = "center"\|14.03% \|- \|align = "center"\|**Row 25** \|align = "right"\|4% \|align = "center"\|0.33% \|  \|align = "right"\|1.0% \|align = "center"\|12.68% \|- \|align = "center"\|**Row 26** \|align = "right"\|2% \|align = "center"\|0.17% \|  \|align = "right"\|0.5% \|align = "center"\|6.17% \|}

Cell formulas:

  
  
{\| style="margin:1em auto 1em auto;" cellpadding= "3" border="1" style="border:1px solid black; border-collapse: collapse;"

\| width="10%"\|  \|align = "center" \|**Annual yield  
(column K)** \|align = "center" \|**Nominal monthly rate** \|align = "center" \|  \|align = "center" \|**Monthly rate  
(column N)** \|align = "center" \|**Effective annual yield** \|- \|align = "center"\|**Row 22** \|align = "right"\|0.1 \|=NOMINAL(K22,12)/12 \|  \|align = "right"\|0.02 \|align = "center"\|=EFFECT(N22\*12,12) \|- \|align = "center"\|**Row 23** \|align = "right"\|0.08 \|=NOMINAL(K23,12)/12 \|  \|align = "right"\|0.015 \|align = "center"\|=EFFECT(N23\*12,12) \|- \|align = "center"\|**Row 24** \|align = "right"\|0.06 \|=NOMINAL(K24,12)/12 \|  \|align = "right"\|0.011 \|align = "center"\|=EFFECT(N24\*12,12) \|- \|align = "center"\|**Row 25** \|align = "right"\|0.04 \|=NOMINAL(K25,12)/12 \|  \|align = "right"\|0.01 \|align = "center"\|=EFFECT(N25\*12,12) \|- \|align = "center"\|**Row 26** \|align = "right"\|0.02 \|=NOMINAL(K26,12)/12 \|  \|align = "right"\|0.005 \|align = "center"\|=EFFECT(N26\*12,12) \|}

## Unequal payments

You can use the present value formula only if all payments are the same amount. Suppose you have a series of payments that vary every period? The theory is the same - sum the present value of the individual cash flows (payments). The only difference is that you need to use a *present value* function for each payment.

### Example 6 - net present value

Suppose you have the opportunity to purchase an investment which promises to make the following payments every quarter (3 months, see table below). If a 12% interest rate is desired, what is the most that you should pay for it?

You should pay at most \$8,212.79. (Fabozzi, 1997, p. 28) How:

First, note that this states neither the type of interest nor the duration. For this problem, it is 12 % per *year*, but the quarterly interest is defined as 3% = 12% / 4. This is simple interest, no compounding is used.

Because the payments vary every 3 month period, you calculate the present value of each payment. Then, sum the payments to get the total *present value*. Excel already has a function that will do the individual calculations for you, called *Net Present Value*. Note that the answers match (Sum of Column F with Net Present Value in Cell G20).

Displayed values:

  
  
{\| style="margin:1em auto 1em auto;" cellpadding= "3" border="1" style="border:1px solid black; border-collapse: collapse;"

\|align = "center" \|  \|align = "center" \|**Interest rate  
(quarterly) (column C)** \|align = "center" \|**3 month period  
(column D)** \|align = "center" \|**Payment  
(column E)** \|align = "center" \|**Present value  
(column F)** \|align = "center" \|**Net present value  
(column G)** \|- \|align = "center"\|**Row 20** \|align = "center"\|0.03 \|align = "center"\|1 \|align = "center"\|1000 \|align = "right"\|\$970.87 \|align = "right"\|**\$8,212.79** \|- \|align = "center"\|**Row 21** \|align = "center"\|0.03 \|align = "center"\|2 \|align = "center"\|1200 \|align = "right"\|\$1,131.12 \|align = "right"\|  \|- \|align = "center"\|**Row 22** \|align = "center"\|0.03 \|align = "center"\|3 \|align = "center"\|1500 \|align = "right"\|\$1,372.71 \|align = "right"\|  \|- \|align = "center"\|**Row 23** \|align = "center"\|0.03 \|align = "center"\|4 \|align = "center"\|1700 \|align = "right"\|\$1,510.43 \|align = "right"\|  \|- \|align = "center"\|**Row 24** \|align = "center"\|0.03 \|align = "center"\|5 \|align = "center"\|1800 \|align = "right"\|\$1,552.70 \|align = "right"\|  \|- \|align = "center"\|**Row 25** \|align = "center"\|0.03 \|align = "center"\|6 \|align = "center"\|2000 \|align = "right"\|\$1,674.97 \|align = "right"\|  \|- \|  \|  \|  \|align = "right"\|**Sum of Present value:** \|align = "right"\|**\$8,212.79** \|align = "right"\|  \|}

Cell formulas:

  
  
{\| style="margin:1em auto 1em auto;" cellpadding= "3" border="1" style="border:1px solid black; border-collapse: collapse;"

\|align = "center" \|  \|align = "center" \|**Interest rate (quarterly)  
(column C)** \|align = "center" \|**3 month period  
(column D)** \|align = "center" \|**Payment  
(column E)** \|align = "center" \|**Present value  
(column F)** \|align = "center" \|**Net present value  
(column G)** \|- \|align = "center"\|**Row 20** \|align = "center"\|0.03 \|align = "center"\|1 \|align = "center"\|1000 \|align = "center"\|=PV(C20,D20,0,-E20) \|align = "center"\|=NPV(C20,E20:E25) \|- \|align = "center"\|**Row 21** \|align = "center"\|0.03 \|align = "center"\|2 \|align = "center"\|1200 \|align = "center"\|=PV(C21,D21,0,-E21) \|align = "center"\|  \|- \|align = "center"\|**Row 22** \|align = "center"\|0.03 \|align = "center"\|3 \|align = "center"\|1500 \|align = "center"\|=PV(C22,D22,0,-E22) \|align = "center"\|  \|- \|align = "center"\|**Row 23** \|align = "center"\|0.03 \|align = "center"\|4 \|align = "center"\|1700 \|align = "center"\|=PV(C23,D23,0,-E23) \|align = "center"\|  \|- \|align = "center"\|**Row 24** \|align = "center"\|0.03 \|align = "center"\|5 \|align = "center"\|1800 \|align = "center"\|=PV(C24,D24,0,-E24) \|align = "center"\|  \|- \|align = "center"\|**Row 25** \|align = "center"\|0.03 \|align = "center"\|6 \|align = "center"\|2000 \|align = "center"\|=PV(C25,D25,0,-E25) \|align = "center"\|  \|- \|  \|  \|  \|align = "right"\|**Sum of Present value:** \|align = "center"\|=SUM(F20:F25) \|align = "center"\|  \|}

### Internal rate of return

Both *Present value* and *Net present value* assume that the interest rate is defined. If you only have the payments, how do you calculate the interest?

Not a problem. Just use the Internal Rate of Return function, [IRR](https://www.bogleheads.org/wiki/%3A), to find the yield (internal rate of return). Finding the solution is somewhat more complicated and best left to Excel. Refer to Microsoft's help for information on the IRR function. Pay special attention to setting up the problem. The sum of the income and payments must be zero for the function to work.

For investments that are *not* periodic, where there are arbitrary contributions and withdrawals, use [XIRR](https://www.bogleheads.org/wiki/%3A).

[XIRR](https://www.bogleheads.org/wiki/%3A) is the best and most accurate method for calculating your rate of return, if you know the dates you made your investment contributions and your withdrawals. This method is far more accurate than annual average returns, as contributions and withdrawals (cash flows) are weighted for both time and value.[^23] See the Excel help file to understand how it works.

## Notes

## See also

- [Bond pricing](../geral/bond-pricing-e671.md)
- [Bond yield](../geral/bond-yield-abec.md)
- [Comparing CDs](../geral/comparing-cds-cca1.md)
- [Calculating personal returns](../meta/calculating-personal-returns-13bd.md)
- [Using a spreadsheet to maintain a portfolio](../meta/using-a-spreadsheet-to-maintain-a-portfolio-3fe9.md)

## References

## External links

- [Understanding The Time Value Of Money](https://www.investopedia.com/articles/03/082703.asp), from Investopedia
- [Frank J. Fabozzi](../geral/frank-j-fabozzi-6e13.md), *[Fixed Income Mathematics, Analytical & Statistical Techniques](https://www.bogleheads.org/wiki/Special%3ABookSources/978-0786311217)*, 3rd edition. Also available: [4th edition](https://www.bogleheads.org/wiki/Special%3ABookSources/978-0071460736)
- Files used for this article (download from Google Docs): [Comparing Investments.zip](https://docs.google.com/leaf?id=0B8VSNcUR-B6IMzYxZTUyMWYtMzdmZS00YzE2LWExYTEtNTk2NDAwMmU3NDJm)
  - No account required. Contains MS PowerPoint, MS Excel in Office 2003 compatible format.
- [Net present value](https://www.bogleheads.org/wiki/Wikipedia%3ANet_present_value), from Wikipedia
- [Internal rate of return](https://www.bogleheads.org/wiki/Wikipedia%3AInternal_rate_of_return), from Wikipedia
- [Time Value of Money and Financial Calculator Tutorials](https://www.tvmcalcs.com/) - Time Value of Money using Microsoft Excel and financial calculators. Example files are available for download.
  - [Microsoft Excel as a Financial Calculator Part I](https://www.tvmcalcs.com/calculators/excel_tvm_functions/excel_tvm_functions_page1)
  - [Loan Amortization with Microsoft Excel](https://www.tvmcalcs.com/calculators/apps/excel_loan_amortization)

### Cash flow diagrams

- [HP-12C Financial Calculator User's Guide](https://h10032.www1.hp.com/ctg/Manual/c00363319.pdf), from [Hewlett-Packard](https://www.hp.com/#Product)
- [Time Value of Money Concepts](https://web.archive.org/web/20210424150621/https://frickcpa.com/tvom/TVOM_CashFlowDiagram.asp), from David R. Frick & Co. Archived from [the original](https://frickcpa.com/tvom/TVOM_CashFlowDiagram.asp) on April 24, 2021.

### Excel functions

Microsoft's help files are well documented with working examples for each function. If using Open Office, Microsoft descriptions may be more informative. Enable browser cookies to view.

- [PV](https://support.office.com/en-us/article/PV-function-23879d31-0e02-4321-be01-da16e8168cbd), Present Value.
- [NPV](https://support.office.com/en-US/article/NPV-function-8672CB67-2576-4D07-B67B-AC28ACF2A568), Net Present Value
- [IRR](https://support.office.com/en-US/article/IRR-function-64925EAA-9988-495B-B290-3AD0C163C1BC), Internal Rate of Return
- [XIRR](https://support.office.com/en-US/article/XIRR-function-DE1242EC-6477-445B-B11B-A303AD9ADC9D), Internal Rate of return for cash flows that are *not* periodic
- [Effect](https://support.office.com/en-US/article/EFFECT-function-910D4E4C-79E2-4009-95E6-507E04F11BC4), Convert to Effective annual yield from the periodic rate
- [Nominal](https://support.office.com/en-US/article/NOMINAL-function-7F1AE29B-6B92-435E-B950-AD8B190DDD2B), Convert to Periodic interest rate from the effective annual yield
- [RATE](https://support.office.com/en-US/article/RATE-function-9F665657-4A7E-4BB7-A030-83FC59E748CE), Interest rate per period of an annuity

### Forum discussions

- [\$140,000 over 3 years or \$160,000 over 5 years](https://www.bogleheads.org/forum/viewtopic.php?p=666701)
- [New in Wiki - Comparing Investments](https://www.bogleheads.org/forum/viewtopic.php?p=686869)
- [Using XIRR in Excel](https://www.bogleheads.org/forum/viewtopic.php?t=51221)

[^1]: [Open Office Calc Financial functions](https://wiki.services.openoffice.org/wiki/Documentation/How_Tos/Calc:_Financial_functions). For example PV(rate; numperiods; payment; futurevalue; type) is identical.

[^2]: [Understanding the Time Value of Money](https://www.investopedia.com/articles/03/082703.asp), Investopedia

[^3]: Calculating the *present value* is also referred to as *discounting*. The interest rate is referred to as the *discount rate* and *present value* is also known as *discounted value*.

[^4]: Frank J. Fabozzi, *Fixed Income Mathematics, Analytical & Statistical Techniques*, McGraw-Hill, 1997

[^5]: The graphs on this page are not from this text, but were derived by the wiki author. There are no spreadsheet programs used in this book- the examples are used to verify results from Excel.

[^6]: [HP-12C Calculator User's Guide](https://h10032.www1.hp.com/ctg/Manual/c00363319.pdf) Page 34. Financial Calculations and the Cash Flow Diagram (updated by wiki author for Excel)\]

[^7]:

[^8]:

[^9]: From forum member dratkinson, via PM.

[^10]:

[^11]: See: Excel help for PV().

[^12]: [HP 12c Calculator - Time Value of Money (TVM) Calculation](https://hpofficesupply.com/wp-content/uploads/2021/10/HP-12c-Calculator-Time-Value-of-Money-TVM-Calculation.pdf), HP

[^13]: Comments and detailed solution from forum member dratkinson via PM.

[^14]:

[^15]: From [Understanding The Time Value Of Money](https://www.investopedia.com/articles/03/082703.asp), but extended to show the break-even point.

[^16]: [\$140,000 over 3 years or \$160,000 over 5 years](https://www.bogleheads.org/forum/viewtopic.php?p=666701)

[^17]:

[^18]: [Compounding Interest: Formulas and Examples](https://www.investopedia.com/terms/c/compounding.asp), Investopedia

[^19]:

[^20]: [New in Wiki - Comparing Investments](https://www.bogleheads.org/forum/viewtopic.php?p=686869)

[^21]:

[^22]:

[^23]: [Using XIRR in Excel](https://www.bogleheads.org/forum/viewtopic.php?t=51221)
