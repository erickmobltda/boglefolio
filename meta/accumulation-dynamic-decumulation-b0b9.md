---
titulo: "Accumulation-dynamic decumulation"
fonte: "https://www.bogleheads.org/wiki/Accumulation-dynamic_decumulation"
revisado_em: "2026-10-13"
licenca: "CC BY-SA 4.0"
categorias: ["google docs.spreadsheets", "portfolio withdrawals"]
---

# Accumulation-dynamic decumulation

**Accumulation-dynamic decumulation (ADD)** is a percentage withdrawal method that reduces the risk of withdrawal volatility. It can be used as an extension of either [constant percentage withdrawal](../geral/withdrawal-methods-5856.md) or [variable percentage withdrawal](../meta/variable-percentage-withdrawal-86a8.md). To manage short term withdrawal volatility, ADD uses asset smoothing. For the medium term, it uses an increase cap. For the long term, it uses a reserve.

Each year, the smoothed value of the fund determines the regular withdrawal, which is capped if the assets produced an excessive return. A reserve withdrawal is determined to maintain 95% of previous high water mark withdrawals. The spreadsheet allows [backtesting](../meta/simba-s-backtesting-spreadsheet-b19d.md), using a US-only data set, covering 1871-2017.[^1]

## Download location

Download the latest ADD spreadsheet from the links below. The light version supports comparing various strategies over a single year. The full version supports backtesting over the last century for various configurations:

### Dropbox

- **For the light version:** [Light ADD Spreadsheet (version: September 26, 2018)](https://www.dropbox.com/s/xq3dpv94y57sqvd/Small_Accumulation-Dynamic%20Decumulation_v1_0.xlsx).
- **For the full version:** [Full ADD Spreadsheet (version: September 26, 2018)](https://www.dropbox.com/s/f0grsh128wqp00u/Accumulation-Dynamic%20Decumulation_v1_4.xlsx).

### Google Drive

- **For the light version:** [Light ADD Spreadsheet (version: September 26, 2018)](https://drive.google.com/open?id=1eay-JodKKRpWE2poPnXwhTNOxLydH-WX).
- **For the full version:** [Full ADD Spreadsheet (version: September 26, 2018)](https://drive.google.com/open?id=1Av63xlMIj4ba3FLnW709Siaz74BxeD7I).
- Hover your mouse near the top of the page and click on the icon to download the file.
  - If you see an error message when previewing the document, click on the Download icon underneath the message.

## Spreadsheet compatibility

The spreadsheet is relatively large. It may take a while to load, up to five minutes. It was developed using Excel, and also tested using Google Sheets for compatibility. You might see some compatibility issues if you use other spreadsheet products.

## Screenshots

||
||
||

**Screenshot**

## Reserve

ADD sets aside 25% in case of any adverse deviation. This reserve is used if the regular withdrawal falls below 95% of the high water mark of the previous withdrawal. It establishes a maximum reserve of 10%, to prevent reserve fund depletion. The objective is to allow withdrawal drops during market downturn up to a predetermined level. If the market never recovers, further cuts must be made. Effectively, 5% (100%-95%) of the yearly regular withdrawal is a bonus which may not be available next year. Any excessive reserve can be used for any emergencies without worrying too much about the repercussions.

Example:

- Highest prior withdrawal = \$50,000
- Current regular withdrawal = \$40,000
- Reserve withdrawal = \$7,500 = \$50,000 × 95% - \$40,000

## Capping

ADD caps the withdrawal or expected withdrawal based on last year. The cap is protection against any adverse deviation in the middle terms. Different caps levels are used for before, on and after retirement. During prolonged economic growth the cap increases by 1% over each previous year's cap.

Example:

- Prior regular withdrawal = \$50,000
- Current cap regular withdrawal = \$52,500 = \$50,000 × 105%

## Smoothing

ADD smooths the short-term withdrawal using [linear smoothing](../geral/linear-smoothing-8981.md) (similar to the moving average) of the average fund value over the last five years, adjusted for inflation. You can consider this smoothed market value to be the average market value over the last five years. Short term fluctuations are delayed through the following years. If the market goes up and down during the period, the smoothed value reduces some short-term volatility.[^2]

## Philosophy

ADD considers not only decumulation, but also the accumulation phase. Using past data can reduce retirement date risk and sequence of return risk. Retiring before or after a crash should not produce a drastically different withdrawal. Instead, the decumulation strategy should be designed for the long term, and without too much focus on current market value. The decumulation strategy has to endure many years of market fluctuation.

While smoothing and an increase cap may be (and are) used as a "market timing strategy", the aim of this strategy is not to time the market. Smoothing reduces the volatility of withdrawal. The increase cap and the reserve protect against adverse deviation. Decumulation that is unsmoothed, uncapped, and with no reserve may provide more cash flow than the alternative. These strategies aim to reduce withdrawal volatility regardless of market condition.

Inflation used to be a greater risk than it is now. Most federal banks around the world have low inflation targets.[^3][^4] The ADD strategy default focuses on nominal terms. However, there is an option to adjust for real terms.

## Parameters

There are four major decisions to make:

- Asset allocation (Data tab cell B21): This should be based on your need, ability and willingness to take on risk.
- Withdrawal pattern (Data tab cell I17): Select Constant Percentage Withdrawal (CPW) or Variable Percentage Withdrawal (VPW). CPW allows for endowment like cash flow, which never depletes the funds and may have more funds at death than at retirement. VPW instead tries to withdraw increasing amounts of money through retirement. This uses most of the available funds before death, but it leaves less for bequests to heirs.
- Protecting against inflation (Data tab cell J26): Retirees are known to need less year to year.[^5] With a target inflation rate of 2%, it is reasonable to not protect against inflation and enjoy greater withdrawal now and less later. If you want more, or the same, real value later, set this parameter to "On".
- Withdrawal percentage (Data tab cell H20, J20): This depends on the previous three decisions and on risk tolerance. For ADD with CPW, 5.5-6.5% provides low to medium risk without inflation protection. With inflation protection, 3.5-4.0% provides low to medium risk. For ADD with VPW, it multiplies the VPW prescribed withdrawal rate by 100-130%, to give low to medium risk without inflation protection. With inflation protection, the multiplication factor is 70%-90%, to provide low to medium risk. Although these seem like high withdrawal rates, the effective withdrawal will be about 75% of these due to the 25% reserve.

Other parameters can be found under the advance parameter tab.

### ADD manual process

ADD is best used in conjunction with guaranteed base income from [Social Security](../regras-eua/social-security-1bc1.md), pensions and, if necessary, an inflation-indexed [Single Premium Immediate Annuity](../geral/immediate-fixed-annuity-4f66.md) (SPIA).

Between retirement and the start of Social Security pension, you can use a simple [CD](https://www.bogleheads.org/wiki/CD) ladder for missing payments. For the purposes of ADD calculations, you should **not** consider the money set aside in this [CD](https://www.bogleheads.org/wiki/CD) ladder as part of your portfolio.

There is a suggestion to delay the Social Security pension to age 70, to increase base income - see: [Delay Social Security to age 70 and Spend more money at 62](https://www.bogleheads.org/forum/viewtopic.php?t=102609).

1.  Split the retirement fund into regular fund (75%) and reserve (25%).
2.  The following procedure should be repeated **each year** before retirement and after retirement:
    1.  Calculate the smoothed regular fund value
    2.  Multiply the **regular withdrawal percentage** by the smoothed regular fund value. Use the **regular withdrawal percentage** based on either [Variable percentage withdrawal](../meta/variable-percentage-withdrawal-86a8.md) (prescribed withdrawal rate × 70% to 130%), or [constant percentage withdrawal](../geral/withdrawal-methods-5856.md) (3.5% to 6.5%).
    3.  Multiply last year's withdrawal or expected withdrawal by the increase cap, to limit the previous result. If before retirement, use a cap of 115%. If at retirement, use a cap of 108%. If after retirement, use a cap of 105%.
    4.  Find the maximum previous withdrawal after retirement.
    5.  Multiply the maximum previous withdrawal by the reserve protection (95%).
    6.  Subtract the previous result over the regular withdrawal. The difference is the reserve withdrawal amount.
    7.  Cap this reserve withdrawal amount to 10% of the reserve fund.
    8.  Withdraw the **withdrawal amount** from the regular fund, the **reserve withdrawal amount** from the reserve fund, and *rebalance* your portfolio.
3.  Every few years, you should *review* your overall retirement plan.
4.  Around age 80, it is important to consider using part (but not all) of your remaining portfolio to buy an *inflation-indexed* Single Premium Immediate Annuity (SPIA), so that your total *non-portfolio* income (including Social Security, pension, and other lifelong income) is enough to live comfortably, independent of future portfolio withdrawals. This aims to reduce the financial risks associated with living past age 100.
5.  It is suggested that you limit the withdrawal percentage to no more than 10%, after buying the inflation-indexed SPIA.

### With the spreadsheet

1.  Save a copy of spreadsheet on your computer. The spreadsheet is slow otherwise.
2.  Open the spreadsheet with Microsoft Excel or Google Sheets.
3.  Click on the **Read Me** tab and read its content.
4.  Click on the **Data** tab and:
    1.  Enter the required data: Date of retirement, Birth, ADD Pattern, Asset allocation, Soft Target risk which drives the reserve protection, Inflation protection which will adjust the withdrawal rate, the Balance and Cash flow of your retirement fund of the past few years.
    2.  Enter the optional data: The amount of **Projected contribution** and how fast it is expected to rise. The Hard Target risk which drives the display on the **Back testing** tab. The **other income** you will receive either as indexed pension (Social Security or other) or non-indexed pension. The **Reserve** balance and cash flow if already post retirement.
5.  Click on the **Back testing** tab and:
    1.  Enter the Historical retirement Date you want to compare with other strategies.
    2.  Enter which other withdrawal strategies you want to compare.
    3.  Enter which other historical retirement date you want to compare using ADD withdrawal.
6.  Click on the **Advance Parameters** tab if you want to further test with other settings
    1.  **Each year**:
        1.  Check that the [asset allocation](../geral/asset-allocation-aced.md) corresponds to your planned portfolio allocation for the upcoming year (**stocks** and **bonds**). If necessary, adjust the values. (This happens, for example, when a retirement portfolio is on a [glide path](../regras-eua/glide-paths-2a1b.md).).
        2.  At the beginning of the year, enter the **Balance** of your regular and reserve portfolio to compute the **Suggested Withdrawal** amount under the Back testing tab using real retirement date as the historical retirement date.
        3.  *Make* the withdrawal and *rebalance* your portfolio (*at the beginning of the year!*).
    2.  Every few years, you should *review* your overall retirement plan.
    3.  Around age 80, if you're still alive, it is important to consider using part (but not all) of your remaining portfolio to buy an *inflation-indexed* Single Premium Immediate Annuity (SPIA), so that total *non-portfolio* income (including Social Security, pension, and other lifelong income) is sufficient to live comfortably, independently of future portfolio withdrawals. This aims to reduce the financial risks associated with living past age 100.
    4.  It is suggested to limit the withdrawal percentage to no more than 10%, after buying the inflation-indexed SPIA.

## Support

Ongoing discussion and support is in [Accumulation-Dynamic Decumulation Strategy](https://www.bogleheads.org/forum/viewtopic.php?t=243791).

## See also

- [Simba's backtesting spreadsheet](../meta/simba-s-backtesting-spreadsheet-b19d.md)
- [Withdrawal methods](../geral/withdrawal-methods-5856.md)
- [finiki:Variable percentage withdrawal](https://www.bogleheads.org/wiki/finiki%3AVariable_percentage_withdrawal), for the Canadian version

## References

## Further reading

- ADD study: [Accumulation-Dynamic Decumulation study](https://www.dropbox.com/s/1r214t09ub6j6mg/AccumulationDecumulationStrategyV1.4.pdf) (Patrice Leblanc) provides a more in-depth analysis of the method and results.

*(Tabela ou planilha incorporada: nao veio na exportacao, ver a fonte.)*

[^1]: Robert Shiller, [Long term stock, bond, interest rate and consumption data since 1871](https://www.econ.yale.edu/~shiller/data.htm).

[^2]: Patrice Leblanc, [Accumulation-Dynamic Decumulation study](https://www.dropbox.com/s/1r214t09ub6j6mg/AccumulationDecumulationStrategyV1.4.pdf), Available from Dropbox, 2018

[^3]: [The Fed - Why does the Federal Reserve aim for inflation of 2 percent over the longer run?](https://www.federalreserve.gov/faqs/economy_14400.htm), US Federal Reserve

[^4]: [Monetary policy](https://www.bankofcanada.ca/core-functions/monetary-policy/), Bank of Canada

[^5]: [Why your retirement income doesn’t need to keep pace with inflation](http://business.financialpost.com/personal-finance/family-finance/why-your-retirement-income-doesnt-need-to-keep-pace-with-inflation), Financial Post, October 21, 2015
