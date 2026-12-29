---
titulo: "Simba's backtesting spreadsheet"
fonte: "https://www.bogleheads.org/wiki/Simba%27s_backtesting_spreadsheet"
revisado_em: "2026-03-28"
licenca: "CC BY-SA 4.0"
categorias: ["google docs.spreadsheets", "resources and links"]
---

# Simba's backtesting spreadsheet

**Simba's backtesting spreadsheet** describes a spreadsheet originally developed by forum member *Simba*. It is designed to act as a reference for historical returns, and a way to analyze a portfolio based on such historical data. *Simba* no longer maintains the spreadsheet, but other forum members continue to support it and to expand functionality, as a Bogleheads community project.

**Aviso (notice):** This spreadsheet and the information it contains is intended for your personal, non-commercial, use only (that is, for educational purposes). This is a learning, researching and teaching tool, nothing more.

## Backtesting

*Backtesting* is a way of testing a predictive model using existing historical data.[^1] It is also often used to analyze the past for research purposes. It is particularly useful as a way to quantitatively measure the impact that [asset allocation](../geral/asset-allocation-aced.md) had (in known history) on possible investment strategies.

Backtesting tries to estimate the performance of a strategy by assuming that this strategy was used in the past. It requires enough detail to fully simulate the past conditions; lack of this detail is a limiting factor. It can also be limited by an inability to model strategies that would affect historical prices.

Finally, backtesting, like other modeling, is limited by potential overfitting. That is, it is often possible to find a strategy that would have worked well in the past, but will not work well in the future.

Despite these limitations, backtesting can give you valuable information that is otherwise unavailable when models and strategies are tested on synthetic data.

## Spreadsheet overview and download instructions

For a discussion of the spreadsheet, see: [Simba's backtesting spreadsheet \[a Bogleheads community project\]](https://www.bogleheads.org/forum/viewtopic.php?t=2520).

You can find the latest version and download instructions **\[here\]**.

The **README** tab contains detailed instructions, a glossary, and a revision history. Below is a brief overview of the individual worksheets:

- **Analyze_Portfolio** gives you a simple way to customize the asset allocation of a single portfolio and study its historical performance over specific time periods. This worksheet compares a custom portfolio to a benchmark portfolio (for example, 60/40) and offers charts and statistics to illustrate respective growth, drawdowns and more.
- **Compare_Portfolios** allows you to compare two sets of 5 different portfolios, along with the ability to change the portfolios' composition, the time period you are looking at, and to check the impact on various metrics and charts.
- **Lazy_Portfolios** compares 25 predefined portfolios, and provides risk/return statistics and charts for all portfolios.
- **Portfolio_Math** calculates portfolio returns for all combinations of interest and performs most of the 'under the hood' calculations.
- **Analyze_Series** investigates annual returns for all selected data series. It gives you a selection of various statistics, as well as a correlation matrix and rolling returns over various time periods.
- **Data_Series** provides a selection mechanism, letting you choose the data series to analyze and combine into portfolios in the rest of the spreadsheet.
- **Raw_Data** provides a dynamic splicing mechanism to combine historical raw annual returns (for example, funds, indices and synthetic models) into full data series, while applying expense ratio adjustments.
- **Raw_ER** provides a dynamic splicing mechanism to combine historical raw expense ratios into full series.
- **Data_Sources** identifies the various data sources used in this spreadsheet. More details on a per data series basis can be found in Raw_Data.

## Historical returns

The spreadsheet shows an extensive set of historical returns for various types of passive index funds, and also a few active funds. Most funds are from Vanguard and all corresponding historical returns have been validated with Vanguard. All returns are expressed as total returns; that is, including dividends. It assumes that you are based in the US, and shows returns in USD.[^2]

When actual fund returns are not available (for example, early years), the spreadsheet tries to provide credible numbers to extend the fund's history. It does this using returns from corresponding indices, and in some cases, using a synthetic model.

In general, fairly good quality data is available starting in 1927 for U.S. stocks and bonds. Most International returns are available starting in 1970. Most sector returns are not available before 1985.

The *Raw_Data* worksheet is the main repository for historical data. The *Data_Series* worksheet assembles a synthetic list of data series returns and can be easily copied in another spreadsheet. This means you can perform different types of backtesting analysis from the tools provided by the *Simba* spreadsheet.

## Telltale chart

*Ver tambem: [Telltale chart](../geral/telltale-chart-4156.md)*

[John Bogle](../geral/john-bogle-f1fb.md) wrote:[^3]

> A telltale chart is devised simply by dividing the cumulative returns of one data series into another (the benchmark).

The *Simba* spreadsheet can generate this type of chart, comparing the trajectory of historical returns for the various portfolios of interest to a Telltale benchmark (itself a portfolio) in a relative manner.

Using Telltale charts can be very informative, truly 'telling the tale' of what happened over time to portfolio trajectories, illustrating return to the mean properties, or their lack.

It is interesting to observe that *growth charts* are actually a special form of *telltale charts*, and can be generated by the same tool.

The *Compare_Portfolios* worksheet provides a telltale/growth chart. You can be use this in multiple ways:

- as a regular (nominal) growth chart, showing the growth of an initial investment over time, in nominal terms,
- as an inflation-adjusted growth chart, showing the growth of an initial investment over time, in real terms,
- as a Telltale chart showing the relative growth over time of the portfolios of interest compared to the benchmark.

You can find some typical examples of Telltale charts generated with the *Simba* spreadsheet here: [Telling Tales – 2017 update](https://finpage.blog/2018/02/15/telling-tales-2017-update). (link quebrado)

## Compatibility

The spreadsheet is maintained using Microsoft Excel 2021, and provided in XLSX format. It should be compatible with most versions of Microsoft Excel.

It should work fairly well with recent versions of [LibreOffice Calc](https://www.libreoffice.org/discover/calc/), with some minor limitations (for example, dynamic chart titles do not automatically update). Once you have downloaded the file from Google Drive, open the file and save it in the suggested "ODF" default format. Otherwise, this will not preserve the correct format for the charts.

Compatibility with Google Sheets is limited. The calculations and statistics appear to work well, while the charts do not work properly.

## Inner workings

As any complex spreadsheet, the inner workings of the Simba spreadsheet may not be quite obvious by just looking at formulas. The following series of blog articles document various aspects of how it actually works.

- [Simba backtesting spreadsheet: a layered structure](https://www.bogleheads.org/blog/2018/02/02/inner-workings-of-the-simba-backtesting-spreadsheet-a-layered-structure/), describes how the spreadsheet is constructed, and gives an overview of its layered structure.
- [Simba backtesting spreadsheet: risk metrics, risk ratios](https://www.bogleheads.org/blog/2018/02/04/simba-backtesting-spreadsheet-risk-metrics-risk-ratios): the details of calculations of risk metrics (for example, volatility, drawdowns, and so on) and risk ratios (such as Sharpe, Sortino, and similar).
- [Simba backtesting spreadsheet: advanced topics](https://www.bogleheads.org/blog/2018/02/04/simba-backtesting-spreadsheet-advanced-topics): addresses on more advanced topics (for example, unbalancing, and safe withdrawal rate).
- [Simba backtesting spreadsheet: miscellaneous topics](https://www.bogleheads.org/blog/2018/02/05/simba-backtesting-spreadsheet-miscellaneous-topics): addresses a few miscellaneous topics (for example, end label on charts, compatibility issues, and spreadsheet analytics).

## Notes

## References

## External links

- [Spreadsheet for backtesting (includes TrevH's data)](https://www.bogleheads.org/forum/viewtopic.php?t=2520), forum thread containing Simba's spreadsheet.
- [Issues Related to Back Testing](https://www.financialtrading.com/issues-related-to-back-testing/), from FinancialTrading.com
- [Backtesting: Definition, How It Works, and Downsides](https://www.investopedia.com/terms/b/backtesting.asp), from Investopedia

*(Tabela ou planilha incorporada: nao veio na exportacao, ver a fonte.)*

[^1]: [Backtesting](https://www.bogleheads.org/wiki/wikipedia%3ABacktesting), on Wikipedia

[^2]: Canadian investors can uses special settings to view portfolios using Canadian passive funds, and with returns shown in CAD.

[^3]: John Bogle, [The Telltale Chart](https://johncbogle.com/speeches/JCB_Morningstar_6-02.pdf), Morningstar Investment Forum, June 26, 2002
