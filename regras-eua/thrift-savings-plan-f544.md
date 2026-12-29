---
titulo: "Thrift Savings Plan"
fonte: "https://www.bogleheads.org/wiki/Thrift_Savings_Plan"
revisado_em: "2026-03-03"
licenca: "CC BY-SA 4.0"
categorias: ["employer provided retirement plans", "pages requiring annual tax updates", "thrift savings plan"]
---

# Thrift Savings Plan

The Federal **Thrift Savings Plan** (TSP) is a retirement savings plan for civilian and military employees of the US Government. It is similar to a [401(k)](../regras-eua/401-k-00ac.md) in that it is a defined contribution plan managed by the employee, and it has the same contribution limits.[^1]

## Funds

There are five core funds in the TSP and a family of [Lifecycle funds](../regras-eua/tsp-lifecycle-funds-db82.md) that invest in the core funds. The core funds are:

- **[G Fund](../regras-eua/g-fund-d204.md)**: a uniquely attractive bond fund that provides yields similar to an intermediate-term Treasury bond fund, but with the stability of principal of a money market fund, and no default risk.
- **F Fund**: a fixed income index [commingled trust](../regras-eua/collective-investment-trusts-a22e.md) that tracks the [Bloomberg US Aggregate Bond Index](../geral/bloomberg-us-aggregate-bond-index-e199.md).
- **C Fund**: a large-to-mid cap stock index commingled trust that tracks the [S&P 500 index](../geral/s-p-500-index-8b8b.md).
- **S Fund**: a mid-to-small cap stock index commingled trust that tracks the Dow Jones US Completion Total Stock Market Index, commonly known as an [Extended market index fund](../geral/extended-market-index-fund-7906.md).
- **[I Fund](../regras-eua/i-fund-1b46.md)**: an international stock index commingled trust that tracks the MSCI All Country World Ex-US Investible Market Index (a total international index) except for China and Hong Kong.

As well as these core funds, the TSP offers Lifecycle (L) funds. Each of the L funds are [target date funds](../geral/target-date-funds-5d33.md). These maintain a mix of the above five core funds that adjusts over time according to the employee's expected retirement date.[^2] The TSP Lifecycle funds use an active investing approach to set each fund's glide path.

In addition, the TSP offers a [mutual fund window](#Mutual_fund_window "wikilink"), which lets you use almost any mutual fund.

### G Fund

*Ver tambem: [G Fund](../regras-eua/g-fund-d204.md)*

The G Fund is invested in short-term US Treasury securities specially issued to the TSP. Payment of principal and interest is guaranteed by the US Government, so there is no "credit risk". The interest rate resets monthly and is based on the weighted average yield of all outstanding Treasury notes and bonds with four or more years to maturity. Earnings consist entirely of interest income on the securities. Over time, interest on G Fund securities has outpaced inflation and 90-day T-bills.

The G Fund is a uniquely good deal for investors, as it has a risk/return profile unrivaled by any other fixed income instrument:

- It is risk-free, like Treasury bonds;
- The yield is equal to the average of intermediate-term Treasury bonds;
- Like a money market, and unlike Treasuries, its price never goes down;
- And, because it repurchases its bonds daily, it provides some of the inflation protection of [TIPS](https://www.bogleheads.org/wiki/TIPS).

### International funds

*Ver tambem: [I Fund](../regras-eua/i-fund-1b46.md)*

The I Fund is an international stock index commingled trust that tracks the MSCI Ex-US index but excludes China and Hong Kong. It does include other emerging markets, and international small-cap.

### Replicating total stock market

*Ver tambem: [Approximating total stock market](../geral/approximating-total-stock-market-f938.md)*

TSP investors can use the C and S funds to replicate the Total Stock Market. You can hold the C Fund, which tracks the [S&P 500 index](../geral/s-p-500-index-8b8b.md), and the S Fund, which tracks the Dow Jones US Completion Total Stock Market (TSM) Index, in a 5-to-1 ratio to approximate the total stock market. (nota: According to the TSP, "As of December 31, 2024, \[...\] the Dow Jones US Completion TSM Index made up approximately 14% of the market value of the US stock markets; the S&P 500 accounted for the other 86%. Thus, the combined S Fund and C Fund cover virtually all US stocks."[^3])

### Mutual fund window

The mutual fund window lets TSP investors invest in many non-TSP mutual funds. However, the mutual fund window charges additional fees to cover its costs, which make it much less attractive. TSP investors who want non-TSP funds may prefer to hold them at lower cost in an [IRA](https://www.bogleheads.org/wiki/IRA) or [HSA](https://www.bogleheads.org/wiki/HSA). The costs may be reasonable for investors with a very large TSP balance who want to add only a few funds.

Investors can move up to 25% of their TSP to the mutual fund window, with a minimum investment of \$10,000. There is a \$37 annual administrative fee, \$95 annual maintenance fee, and a fee of \$28.75 per trade.[^4]

## Portfolio tracking

### Most similar funds

Because the TSP funds do not have tickers, people occasionally want to know which funds most closely approximate the TSP, to use them as approximate equivalents in spreadsheets and online fund trackers. Vanguard's Institutional funds track the same indexes as the main four TSP funds and are very similar, although all of them have higher fees than the TSP. Comparable funds from [Fidelity](../geral/fidelity-410d.md) are also shown:

| TSP        |                                                                                   | Vanguard       |
|------------|-----------------------------------------------------------------------------------|----------------|
| Fund       | Benchmark                                                                         | Fund           |
| **G Fund** | n/a - see below                                                                   |                |
| **F Fund** | [Bloomberg US Aggregate Bond Index](../geral/bloomberg-us-aggregate-bond-index-e199.md) | \[0222 VBTIX\] |
| **C Fund** | [S&P 500 Index](../geral/s-p-500-index-8b8b.md)                                         | \[0854 VIIIX\] |
| **S Fund** | Dow Jones US Completion TSM Index                                                 | \[0856 VIEIX\] |
| **I Fund** | MSCI Ex-US Ex-China index                                                         | \[0569 VTIAX\] |

There is no good equivalent for tracking the **G Fund**. Many people just use the Vanguard Prime Money Market (\[VMMXX VMMX\]) to simulate the lack of volatility, and adjust the balance upwards every few months to match their G Fund balance.

The I Fund tracks an international index customized to exclude China and Hong Kong. The similar Vanguard and Fidelity index funds include China. Vanguard's fund tracks an FTSE index, while Fidelity's tracks an MSCI index as the I Fund does.

### Historical share prices

The [TSP Share Price History](https://www.tsp.gov/share-price-history/) webpage lets you download historical fund prices in a format that you can import into a spreadsheet.

### Real time tracking

To track TSP fund share prices in real-time in a Google Doc spreadsheet, see [TSP GoogleFinance Tips - Google Sheet](https://docs.google.com/spreadsheets/d/1EkgmcTZn8vcDET9owJUfbfVce8-ZNAHkxkGu3gzZ2p8)[^5] and [How to get real-time share price quotes for TSP Funds in Google Sheets without GoogleFinance](https://www.bogleheads.org/forum/viewtopic.php?t=141547).

## Fees

TSP funds have low [expense ratios](../geral/expense-ratios-51e2.md), typically below 0.05%.[^6] The TSP fund expense ratios are comparable to those of Vanguard and Fidelity. For current and former federal government employees who have access to it, the TSP is usually a good option.[^7]

## Matching

*Ver tambem: [Employer matching contributions](../regras-eua/employer-matching-contributions-09a7.md)*

The federal government matches employee TSP contributions for certain civilian employees, and for members of the military, but not employees under the Civil Service Retirement System. For those qualified for matches, the match rates are: 1% automatic match (independent of employee contribution), followed by 1% for each 1% of employee contribution (up to a maximum of 3%), then 0.5% for each 1% of employee contribution (to an additional 1% maximum). Employees might therefore receive up to 1% + 3% + 1% = 5% of their salary in matching contributions.[^8]

### Gaining the maximum match

Agency matching contributions are made each paycheck. To gain the maximum match, you need to contribute at least 5% throughout the entire year. If you reach the IRS contribution limit for the calendar year, both your contributions and the agency matching contributions will stop automatically.

Therefore, to gain the maximum match, ensure that:

- You contribute at least 5% of your salary for each pay period throughout the year.
- You do not reach the annual IRS contribution limit before the last paycheck.

If you want to meet the IRS annual contribution limit for the year, you need to be careful that you do not hit the limit too early (and miss out on agency matches) or too late (and fall short of the maximum contribution limit). This can be particularly tricky if your salary changes or if you have a variable salary.

Some people also like to front-load contributions earlier in the year. If you do this, ensure that you do not front-load so aggressively that you hit the IRS limit before the end of the year, which could cause you to miss out on the maximum agency match, and do not front-load your contributions to the point where you do not have enough to keep contributing 5% of your salary in each pay period. TSP's online [How Much Can I Contribute?](https://www.tsp.gov/making-contributions/how-much-can-i-contribute/) calculator can help you to ensure that you are contributing the maximum amount. In a typical year there are 26 pay periods, but depending on the calendar year, some years have had a different number of pay periods.

## Fund transfers

You can redistribute TSP assets across funds at any time (called an "Interfund Transfer" or IFT). IFTs submitted before noon Eastern are effective at close of business that day. IFTs submitted later are effective at close of business the following day. The TSP limits the number of IFTs in a month, to reduce the costs of frequent trading. You can make two unrestricted IFTs per calendar month. After that, only IFTs that transfer funds into the G fund are permitted. If one of the first two IFTs in a month moves funds into the G fund, it counts toward the two unrestricted transfers for that month.[^9]

## Transferring into TSP

*Ver tambem: [TSP transfers and rollovers](../regras-eua/tsp-transfers-and-rollovers-8308.md)*

The TSP lets current and former employees of the federal government rollover their 401(k)s and IRAs into the TSP. The TSP does not allow transfers from a [Roth IRA](../regras-eua/roth-ira-bcf3.md).[^10]

## Transferring out of TSP

*Ver tambem: [TSP withdrawals](../regras-eua/tsp-withdrawals-06ec.md)*

When withdrawing funds from the TSP, you cannot easily remove just the Roth TSP portion and leave the Traditional portion. All withdrawals, including Required Minimum Distributions (RMDs), are taken proportionally from Roth and Traditional account balances.

## Qualified charitable distributions

You cannot take [Qualified charitable distributions](../regras-eua/qualified-charitable-distributions-f896.md) (QCDs) from employer-sponsored retirement plans, such as the TSP. You can only take QCDs from an [IRA](https://www.bogleheads.org/wiki/IRA).[^11]

To avoid a taxable event, transfer funds intended for charity into a qualified IRA.

## List of forms

The following list contains all forms used by TSP participants and beneficiaries but not available on the TSP's official website. For the forms available on the TSP's official website, see TSP's [Forms and Resources](https://www.tsp.gov/forms/). Used together, the forms provided here, along with the forms on the TSP's official website, are a useful reference for TSP participants and beneficiaries to see what information is required to complete them, before the actual form submission.

The forms in this list contain a "Do Not Reproduce" watermark, to make it clear that they are copies and not originals that can be printed and used.

- TSP-9 - [Change in Address for Separated Participant](https://drive.google.com/open?id=1ez9otBeFBhTN_UFSwlfd0LAm6B5w0ItR)
- TSP 13-S-C - [Spouse's Election of Court Ordered Payment Method](https://drive.google.com/open?id=1JWF3QJM8Sh4bR49AUlGDy7lenkYr0Sgv)
- TSP 13-S-D - [Spouse's Election of Payment Method for Death Benefit](https://drive.google.com/open?id=1nJZeNYNtZxBnpMzs3u3-pBcz5WR1JmS5)
- TSP-20 - [Loan Application](https://drive.google.com/open?id=144etIHIy8yBrsTHwvalXHzSCjSDq1azh)
- TSP-21-G - [Loan Agreement](https://drive.google.com/open?id=1x_H-Rl0ckDdwgjVN_fEGKw8si-aoRpcR)
- TSP-21-R - [Loan Agreement](https://drive.google.com/open?id=1n9WmtKTJq9GZI0CL-LDyMHRWFTJnedhf)
- TSP 21-R-CL - [Residential Loan Checklist](https://drive.google.com/open?id=1n511oaE91yINau4gdEEFY1pa_wQf559H)
- TSP-44 - [Request for Refund of Excess Employee Contributions](https://drive.google.com/open?id=1kzIwyIafqMz7DpQJ_8UPgNQnYVvV8x87)
- TSP-50 - [Investment Allocation](https://drive.google.com/open?id=1wPTk7eUCMDnRpiySZxzZ4zeNNpFOF1ag)
- TSP-75 - [Aged-Based-In-Service "59 1/2" Withdrawal Requests](https://drive.google.com/open?id=1sZdZx29cQHmu-TcarWpbYWTuqgd0fz-E)
- TSP-76 - [Financial Hardship In-Service Request](https://drive.google.com/open?id=1Z2OtHQb4U-HSYNkRjvP3qFiItJa-WrrJ)
- TSP-81 - [Death Benefit Election for a Non-Spouse Beneficiary](https://drive.google.com/open?id=1mHARTUIsdK_TN-LuS7SSw49wshzGvVlO)
- TSP-82 - [Fraud Complaint Form](https://drive.google.com/open?id=1U3iNFi_hRk8pFNQYj2HpN8RwcvKfcIxo)
- TSP-91 - [Chnage of Address for a Retirement Benefits Court Order Payee](https://drive.google.com/open?id=12cJGCrpc4ReoJNxbIuRtpe7tgqTxEhlo)
- TSP-94 - [Request to Restore an Abandoned Account](https://drive.google.com/open?id=1pNA8NtfIFY5ImIJVtBRjsoXEePJ5u5fT)
- TSP-95 - [Changes to Installment Payments](https://drive.google.com/open?id=1NuSfE_Agzvr6fVMtLxiUP8zgRANFAtU6)
- TSP-99 - [Withdrawal Request for Separated & Beneficiary Participants](https://drive.google.com/open?id=1TOYoL541b-9cPmLOuzawL9avM76eMd2y)

## Notes

## See also

- [TSP share prices for Quicken](../geral/using-open-source-software-for-portfolio-analysis-67d5.md), a Python script (programming language) to extract TSP website historical prices.

## References

## External links

- [TSP main page](https://www.tsp.gov/)
- [A TSP Checkup](https://web.archive.org/web/20180428065944/http://www.morningstar.com/articles/694560/a-tsp-checkup.html) - Morningstar

[^1]: [Brokers Lure Soldiers Out of Low-Fee Federal Retirement Plan - Bloomberg](https://www.bloomberg.com/news/articles/2014-08-12/brokers-lure-soldiers-out-of-low-fee-federal-retirement-plan), Bloomberg, August 12, 2014

[^2]: [Summary of the Thrift Savings Plan](https://www.tsp.gov/publications/tspbk08.pdf), TSP.gov

[^3]: [Fund Information](https://www.tsp.gov/publications/tsplf14.pdf), TSP.gov, June 2025

[^4]: [Mutual Fund Window](https://www.tsp.gov/mutual-fund-window/), TSP.gov

[^5]: [GoogleFinance price quotes for TSP Funds](https://www.bogleheads.org/forum/viewtopic.php?t=141547)

[^6]: [Individual Funds](https://www.tsp.gov/funds-individual/), TSP.gov

[^7]:

[^8]:

[^9]:

[^10]: [Move Money Into the TSP](https://www.tsp.gov/tsp-basics/move-money-into-tsp/), TSP.gov

[^11]: [What are Qualified Charitable Distributions anyway?](https://feea.org/2019/02/qualified-charitable-distributions/), Federal Employee Education & Assistance Fund
