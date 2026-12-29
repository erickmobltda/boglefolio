---
titulo: "Telltale chart"
fonte: "https://www.bogleheads.org/wiki/Telltale_chart"
revisado_em: "2026-01-31"
licenca: "CC BY-SA 4.0"
uso_no_brasil: "direto"
categorias: ["financial theory"]
---

# Telltale chart

The **Telltale chart** is a term popularized by [John Bogle](https://www.bogleheads.org/wiki/John_C._Bogle) for a chart which compares the performance of one security to another.[^1] It is also known as a "price-relative" or "relative strength" chart.[^2]

## Background

In June 2002, John Bogle published his seminal article titled "The Telltale Chart". In this article, he began by:[^1]

> "The Telltale chart"
>
> ...criticizing the vastly over-simplified but typical way we look at long-term results. We hear, for example, that "small-cap stocks outperform large-cap stocks by almost two percentage points a year," \[...\] without acknowledging that each and every comparison we see is period-dependent. Whether or not the period has been selected to prove a point, neither the starting date of a comparison nor its concluding date are random.

He was referring to typical growth charts, which are indeed very sensitive to start and end dates, and tend to hide the periods of time that make a big difference to the trajectory.[^4]

He then suggested the following:[^1]

> "The Telltale chart"
>
> \[...\] that imposing chart... conceals more than it reveals. I would strongly urge you to not accept that conclusion without transforming it into the telltale chart that is devised simply by **dividing the cumulative returns of one data series into another, year after year** - in this case dividing the cumulative large-cap stock return into the cumulative small-cap return.

In other words, a telltale chart shows the aggregate growth of one or several investment assets (e.g. portfolio, fund, individual stock) divided by the aggregate growth of a benchmark asset.

Mathematically speaking, this is a simple way to normalize performance and to display it in a relative manner. Practically speaking, this type of chart can provide remarkable insights, showing the dynamics year over year in a much more effective way than a growth chart.

Telltale charts were originally used by John Bogle to illustrate his strong belief in Return to the Mean (RTM) properties, also known as [mean reversion](../acoes/mean-reversion.md).

## Overview

Here is a *growth chart* comparing US Total Stock Market (TSM), [US REITs](../alternativos/real-estate-investment-trust.md), Total-International, and US Total-Bonds (TBM) from 1972 to 2016, using historical total returns from Vanguard funds and corresponding indices. The investments start with an initial value of \$100. Note that the vertical scale uses a log scale, which is more appropriate for displaying absolute (growing on average) performance.

****Figure 1. Growth Chart Comparison of Several Funds****

We can clearly see that REITs overall performance was impressive, while TBM and International lagged, and that TBM displayed a steady (albeit lackluster) growth. This might lead a casual observer to jump to conclusions, though.

Here is the same information, but using a telltale chart with the US Total Stock Market (TSM) as a benchmark (baseline). This chart displays US Real Estate Investment Trusts (REITs), Total-International (ex-US), and US Total-Bonds (TBM) from 1972 to 2016, using the same returns as for the growth chart. Note that the vertical scale uses a linear scale, not logarithmic, which is more appropriate for displaying relative performance.

****Figure 2. Telltale Chart - Comparison to the US Total Stock Market****

First, let's get acquainted with the mechanics of a telltale chart.

The numbers on the vertical scale quantify the relative performance (REITs grew roughly twice as much as TSM by the end of 2010, on our example chart).

When a line goes up for a period of time, this means that the asset grows significantly faster than the asset used as the benchmark. When a line goes down for a period of time, this means that the asset's performance is lagging compared to the performance of the benchmark, but this doesn't necessarily mean that the growth of the asset is negative - the benchmark could also be growing at the same time.

When a line goes sideways, even if it's positioned significantly higher (or lower) than the benchmark, this means that the growth (or lack thereof) of both the asset and the benchmark are similar, for this period of time.

Telltale charts are very handy because they allow to see on the same visual the overall cumulative trajectory (from start to end) AND what is happening year over year, therefore allowing you to grasp the big picture as well as the underlying dynamics.

Now, back to our example. The *telltale chart* exposes the following performance that is not evident in a *growth chart*.

- Bonds (TBM): We clearly see the changes in directions (relative to TSM) during the major crises (e.g. 1973, 2002, 2009), while the big picture, otherwise, is a lagging performance compared to stocks.
- REIT: We clearly see that the impressive overall performance is mostly due to two 'spurts of growth' (early 1980s and early 2000s), while performance has been very poor (relative to TSM) for 15 years (1985 to 2000). Successfully investing in REITs would have required strong nerves and patience.
- Total-International: It goes up and down and up and down, relative to TSM. This really puts in perspective the lackluster performance of the last 10 years.

## Application

*See also: [Simba's backtesting spreadsheet](../referencia/simba-s-backtesting-spreadsheet.md)*

The Simba's backtesting spreadsheet was developed to analyze a portfolio based on historical returns.

*(Embedded table or spreadsheet: not included in the export, see the source.)*

## Further reading

Telltale charts are based on the simple concept of *relative performance*, or *relative strength*. More information can be found here:

- [Relative Strength](http://www.investopedia.com/terms/r/relativestrength.asp), from Investopedia
- [What is relative strength?](http://www.investopedia.com/ask/answers/06/relativestrength.asp), from Investopedia
- [Measuring Performance With Relative Strength](http://www.aaii.com/stock-investor-pro/article/2-measuring-performance-with-relative-strength), AAII (The American Association of Individual Investors). Nothing about charts, but it explains how to use the information.

## External links

### Forum discussions

- [The Telltale Chart, a terrific tool!](https://www.bogleheads.org/forum/viewtopic.php?t=141149), by forum member longinvest.
- [Care to explain the Telltale chart to a dummy?](https://www.bogleheads.org/forum/viewtopic.php?t=138973), by forum member bonaire27.
- [John Bogle's telltale charts revisited](https://www.bogleheads.org/forum/viewtopic.php?t=183017), by forum member siamond.
- [Telltale Chart App](https://www.bogleheads.org/forum/viewtopic.php?t=220879), by forum member cjg.

[^1]: [The Telltale Chart](http://johncbogle.com/speeches/JCB_Morningstar_6-02.pdf), [John C. Bogle](https://www.bogleheads.org/wiki/John_C._Bogle), Vanguard.com (Bogle_site), June 26, 2002.

[^2]: [Price Relative / Relative Strength](http://stockcharts.com/school/doku.php?id=chart_school:technical_indicators:price_relative), stockcharts.com, viewed August 04, 2017.

[^4]: A growth chart shows the change in value of an investment over time. For example, the "Growth of 10k chart" compares investments at a starting value of \$10,000. See: [Growth Of 10K](http://www.investopedia.com/terms/g/growth-10k.asp), Investopedia.com, viewed August 04, 2017.
