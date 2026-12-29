---
titulo: "Fama-French three-factor model analysis"
fonte: "https://www.bogleheads.org/wiki/Fama-French_three-factor_model_analysis"
revisado_em: "2026-04-23"
licenca: "CC BY-SA 4.0"
categorias: ["financial theory"]
---

# Fama-French three-factor model analysis

**Aviso (notice):** This article is intended for *investing enthusiasts* who wish to analyze historical equity performance. The analysis is used for [tilting](../geral/value-tilting-stock-2c08.md) a portfolio, which intentionally deviates from the [total market approach](../geral/bogleheads-investment-philosophy-87f0.md). Past performance does not predict future performance.

**Aviso (notice):** [finiki:Multifactor investing - a comprehensive tutorial](https://www.bogleheads.org/wiki/finiki%3AMultifactor_investing_-_a_comprehensive_tutorial) contains numerous referenced examples throughout the article, many of which contain a detailed regression analysis. There is no need to repeat those examples here. The [External links](https://www.bogleheads.org/wiki/finiki%3AMultifactor_investing_-_a_comprehensive_tutorial) section contains an example summary, which include both the Bogleheads and Financial Wisdom Forums.

**Fama-French three-factor model analysis** describes aspects of [Fama and French three-factor model](../geral/fama-and-french-three-factor-model-e59c.md) loading (weighting) [factors](../geral/factors-finance-ad54.md)[^1] which determine the [expected return](../geral/risk-and-return-35c9.md) of a portfolio or fund manager performance. These factors are determined by a regression analysis.[^2] Building a portfolio by determining loading factors is known as *multifactor investing.*

## Multifactor investing

*Ver tambem: [finiki:Multifactor investing - a comprehensive tutorial](https://www.bogleheads.org/wiki/finiki%3AMultifactor_investing_-_a_comprehensive_tutorial)*

This article describes the end-to-end process to create and maintain a portfolio. The objective is to match the desired factor loads while optimizing other factors such as costs, (negative) alpha, diversification, and taxes.[^3] The basic steps are:

- Determine equity / fixed income split ([asset allocation](../geral/asset-allocation-aced.md))
- Determine reasonable targets for Fama-French factor tilts
- Choose specific funds for each region
- Choose global asset allocations - Each regional fund must be weighted according to its global allocation[^4]
- Re-adjusting asset allocation
- Maintenance

## Portfolio weighting

Factor weightings of a portfolio are the weighted averages of the factor weightings of all the funds in the portfolio.[^5] For example, a portfolio consisting of 60% of Fund A, and 40% of Fund B with the following factors:

$$Fund_A=60%(1\times(r_{mt}-r_{ft})+0.6\times\mathit{SMB}+0.4\times\mathit{HML})$$

$$Fund_B=40%(1\times(r_{mt}-r_{ft})-0.2\times\mathit{SMB}+0.3\times\mathit{HML})$$ Results in portfolio factor weightings of:

$$Fund_{A+B}=(60%(1)+40%(1))\times(r_{mt}-r_{ft})+(60%(0.6)+40%(-0.2))\times\mathit{SMB}+(60%(0.4)+40%(0.3))\times\mathit{HML}$$

$$Fund_{A+B}=1\times(r_{mt}-r_{ft})+0.28\times\mathit{SMB}+0.36\times\mathit{HML}$$

## Regression analysis model

The regression analysis uses the Fama-French three-factor model as follows.

Define the equation:[^6]

$$r_{it}-r_{ft}=\alpha_i +\beta_{im}(r_{mt}-r_{ft})+\beta_{is}\mathit{SMB}_t+\beta_{ih}\mathit{HML}_t+\epsilon_{it}$$

Configuration:[^7]

- Dependent variable ("Y-axis"): $(r_{it}-r_{ft})$
- Independent variables ("X-axis"): $(r_{mt}-r_{ft})$, ${SMB}_t$, ${HML}_t$

|   **Parameter**   |                                                                                                                                                                                              **Description**                                                                                                                                                                                              |       **Regression Input / Output**        |
|:-----------------:|:---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------:|:------------------------------------------:|
| $(r_{it}-r_{ft})$ |                                                                                                                                                        *Excess return:* (Asset Return - *Risk Free* Return), also known as "Risk Adjusted Return."                                                                                                                                                        | Inputs: asset return, 30-day T-bill return |
|    $\alpha_i$     |                                                                                                                                              *Active return:* The Y-axis intercept of *Excess Return*. An investment's return over its benchmark.[^10][^11]                                                                                                                                               |                   Output                   |
|   $\beta_{im}$    |                                                                                                      *Market loading factor:* A measure of the exposure an asset has to market risk (although this beta will have a different value from the beta in a CAPM model as a result of the added factors).                                                                                                      |                   Output                   |
| $(r_{mt}-r_{ft})$ | *Market:* (Market Return - *Risk Free* Return) the excess return on the market, value-weight return of all CRSP firms incorporated in the US and listed on the NYSE, AMEX, or NASDAQ that have a CRSP share code of 10 or 11 at the beginning of month t, good shares and price data at the beginning of t, and good return data for t minus the one-month Treasury bill rate (from Ibbotson Associates). |             Input: Rm-Rf data              |
|   $\beta_{is}$    |                                                                                                                                                                       *Size loading factor:* The level of exposure to *size* risk.                                                                                                                                                                        |                   Output                   |
|     ${SMB}_t$     |                                                                              *Small Minus Big:* The *size* premium, is the average return on the three small portfolios minus the average return on the three big portfolios, 1/3 (Small Value + Small Neutral + Small Growth) - 1/3 (Big Value + Big Neutral + Big Growth).                                                                              |              Input: SMB data               |
|   $\beta_{ih}$    |                                                                                                                                                                      *Value loading factor:* The level of exposure to *value* risk.                                                                                                                                                                       |                   Output                   |
|     ${HML}_t$     |                                                                                             *High Minus Low:* The *value* premium, is the average return on the two value portfolios minus the average return on the two growth portfolios, 1/2 (Small Value + Big Value) - 1/2 (Small Growth + Big Growth).                                                                                              |              Input: HML data               |
|  $\epsilon_{it}$  |                                                                                                                            A random error, which can be regarded as firm-specific risk.[^12][^13] This is the part of the return which can't be explained by the factors.[^14]                                                                                                                            |            Not applicable.[^15]            |

**Fama-French parameters**[^8][^9]

Regression outputs:[^16]

- Y-axis intercept: $\alpha$
- Coefficients (loading factors, the slope of the line): $\beta_{im}$(Market), $\beta_{is}$ (size), $\beta_{ih}$ (value)

Small/Big and High/Low definitions:[^17]

> The median NYSE size is then used to split NYSE, Amex, and (after 1972) NASDAQ stocks into two groups, small and big (S and B). Most Amex and NASDAQ stocks are smaller than the NYSE median, so the small group contains a disproportionate number of stocks (3,616 out of 4,797 in 1991). Despite its large number of stocks, the small group contains far less than half (about 8% in 1991) of the combined value of the two size groups.  
>   
> We also break NYSE, Amex, and NASDAQ stocks into three book-to-market equity groups based on the breakpoints for the bottom 30% (Low), middle 40% (Medium), and top 30% (High) of the ranked values of BE/ME for NYSE stocks.

## Data quality

There are two metrics, R² and t-values. Use best judgment to determine if the metrics are within acceptable limits. If not, modify input parameters (or assumptions) and repeat the analysis.

### Coefficient of determination

The [Goodness of fit](https://www.bogleheads.org/wiki/wikipedia%3AGoodness_of_fit) of a statistical model describes how well it fits a set of observations. In regression, the R² [Coefficient of determination](https://www.bogleheads.org/wiki/wikipedia%3ACoefficient_of_determination) is a statistical measure of how well the regression line approximates the real data points.[^18] The lower the R², the more unexplained movements there are in the returns data, which means greater uncertainty.

An R² value of 1.0 is a perfect fit. For this analysis, R² applies to the regression of the complete model.[^19] When comparing several portfolios over the same number of samples, the ones with higher R² are explained more completely by the linear model.

### T-statistics

The [t-statistic](https://www.bogleheads.org/wiki/wikipedia%3At-statistic) is a ratio of the departure of an estimated parameter from its notional value and its [standard error](https://www.bogleheads.org/wiki/wikipedia%3AStandard_error). For this analysis, the *t-statistics* apply to each factor.

The confidence levels depend on the number of data points. Refer to the Student's t-distribution [Table of selected values](https://www.bogleheads.org/wiki/wikipedia%3AStudent%27s_t-distribution) on Wikipedia. (Or, do it yourself using TDIST() and TINV() spreadsheet functions.) For a large number of data points, the t-distribution approaches a normal distribution. A t-value of 1 (or -1 for a negative factor) means the standard error is equal to the magnitude of the value itself.

For example, an **HmL** of 0.3 with a t-value of 1 means the standard error of that measurement is also 0.3. For 68% of the time (normal distribution assumed), the true value is 0.3 +/-0.3, or between 0.0 and 0.6.[^20]

If the **HmL** result was again 0.3, but the t-value was 3, the standard error is 0.1. For 68% of the time (normal distribution assumed), the true value is 0.3 +/-0.1, or between 0.2 and 0.4.[^21]

## Applications

### Expected return

Using the Fama-French three factor model:

$$r_{it}-r_{ft}=\alpha_i +\beta_{im}(r_{mt}-r_{ft})+\beta_{is}\mathit{SMB}_t+\beta_{ih}\mathit{HML}_t$$

Move $r_{ft}$ to the right side of the equation.

$$r_{it}=r_{ft} +\beta_{im}(r_{mt}-r_{ft})+\beta_{is}\mathit{SMB}_t+\beta_{ih}\mathit{HML}_t+\alpha_i$$

where $r_{it}$ is the expected return. For example:[^22]

- $r_{ft}=4.67$, $\beta_{im}=0.87$, $(r_{mt}-r_{ft})=2.65$, $\beta_{is}=0.63$, $\mathit{SMB}_t=-8.22$, $\beta_{ih}=0.50$, $\mathit{HML}_t=-12.04$, $\alpha_i=0.05$

$$-4.17%=4.67+(0.87)\times2.65+(0.63)\times(-8.22)+(0.50)\times(-12.04)+0.05$$

### Alpha

Alpha is used to evaluate fund manager performance.

$$r_{it}-r_{ft}=\alpha_i+\beta_{im}(r_{mt}-r_{ft})+\beta_{is}\mathit{SMB}_t+\beta_{ih}\mathit{HML}_t$$

*See: [Evaluating fund managers](../geral/fama-and-french-three-factor-model-e59c.md)*

## Software

- [Kenneth R. French - Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html) - the source of the Fama-French factors.

### R

[RStudio](https://rstudio.org/) is the recommended tool for performing regression analysis.

- [RStudio](https://rstudio.org/), a free and open source integrated development environment (IDE) for [**R**](https://www.r-project.org/) (a free software environment for statistical computing and graphics).
- [Screencast: Fama-French Regression Tutorial Using R](https://www.calculatinginvestor.com/2011/04/19/fama-french-tutorial/), from [The Calculating Investor](https://www.calculatinginvestor.com/) by forum member camontgo.
- [Fama-French Regression example in R](https://www.closetindexer.com/files/Personal/ff/ff_regression.R), R script by forum member ClosetIndexer
- [Factor Attribution « Systematic Investor](https://systematicinvestor.wordpress.com/2012/06/20/factor-attribution/)
  - [Systematic Investor Toolbox](https://github.com/systematicinvestor/SIT/blob/master/R/bt.test.r), (includes the *Three Factor Rolling Regression Viewer* by forum member mas)

### Spreadsheet

- [Rolling Your Own: Three Factor Analysis](https://efficientfrontier.com/ef/101/roll101.htm) [William Bernstein](../geral/william-bernstein-67f8.md) EF (Winter 2001) - an excellent tutorial on how to do this in Excel.

### Rolling regression viewer

- [mas financial tools](https://mas.xtreemhost.com/), experimental java utility by forum member mas.

### Online factor regression analysis tool

[Portfolio Visualizer](https://www.portfoliovisualizer.com/PerformFactorAnalysis), by forum member pvguy, is an easy-to-use online tool to determine Fama-French factors for one or more assets.

## Notes

## See also

- [CAPM - Capital Asset Pricing Model](../geral/capm-capital-asset-pricing-model-f8d7.md)
- [Expected return](../geral/risk-and-return-35c9.md)
- [Fama and French three-factor model](../geral/fama-and-french-three-factor-model-e59c.md)
- [Factors (finance)](../geral/factors-finance-ad54.md)

## References

## External links

- [Asset Management: Engineering Portfolios for Better Returns](https://www.ifa.com/Media/Images/ThreeFactorsFamaJr.pdf), [Eugene F. Fama](../geral/eugene-f-fama-dda5.md) (May 1998)
- [Fama–French three-factor model](https://en.wikipedia.org/wiki/Fama%E2%80%93French_three-factor_model), from Wikipedia
- [Capital asset pricing model](https://en.wikipedia.org/wiki/CAPM), from Wikipedia
- [Kenneth R. French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html)

### Forum discussions

- [Larry Swedroe - Saint Louis Post-Dispatch 05/06/07](https://www.bogleheads.org/forum/viewtopic.php?p=28279#p28279), forum post by [Larry Swedroe](../geral/larry-swedroe-ac61.md). A tutorial on Fama and French's Three-Factor model, focusing on risk factors as a technique for portfolio diversification.
- [Collective thoughts](https://www.bogleheads.org/forum/viewtopic.php?t=7353#p89854), forum post by Robert T. The best reference collection of anything you need to know about Fama-French, as well as risk factors, risk exposure and more. Includes both equity and fixed income risk.
- [How to get Fama-French EAFE Factors, with results](https://www.bogleheads.org/forum/viewtopic.php?f=10&t=102393), tutorial by forum member ClosetIndexer

### Other references

- [Wiki_charts_CAPM_Fama_French_3_factor.ppt (Google Docs)](https://docs.google.com/open?id=0B8VSNcUR-B6Ib29kMGtKUWtMREU) Source file for graphs, MS PowerPoint.

### Bibliography

[TABLE]

[^1]: A factor is a common characteristic among a group of assets. The Fama-French factors of size and book-to-market have cross-sectional characteristics. Hence, the title of the seminal paper "The Cross-Section of Expected Stock Returns" (1992). See: [Factors (finance)](../geral/factors-finance-ad54.md).

[^2]: The concept of regression might sound strange because the term is normally associated with movement backward, whereas in statistics, regression is often used to predict the future. Simply put, regression is a statistical technique that finds a mathematical expression that best describes a set of data. Ref: [Perform a regression analysis](https://office.microsoft.com/en-us/excel-help/perform-a-regression-analysis-HA001111963.aspx), from Microsoft.

[^3]: [Multifactor Investing - A comprehensive tutorial](https://www.financialwisdomforum.org/forum/viewtopic.php?p=478098#p478098), [Financial Wisdom Forum](https://www.financialwisdomforum.org/index.php), direct link to post.

[^4]: [Multifactor Investing - A comprehensive tutorial](https://www.financialwisdomforum.org/forum/viewtopic.php?p=478156#p478156), direct link to post.

[^5]:

[^6]: Frank J. Fabozzi; Edwin H. Neave; Guofu Zhou (eds). "14: Capital Asset Pricing Model". Financial Economics. John Wiley & Sons. © 2011. ISBN 0-470596-20-1

[^7]:

[^8]: [Description of Fama/French Factors](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/f-f_factors.html), from the [Kenneth R. French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html)

[^9]: [Rolling Your Own: Three Factor Analysis](https://efficientfrontier.com/ef/101/roll101.htm), [William Bernstein](../geral/william-bernstein-67f8.md) (Winter 2001)

[^10]: Kent L. Womack, and Ying Zhang, "[Understanding Risk and Return, the CAPM, and the Fama-French Three-Factor Model](https://ssrn.com/abstract=481881)", Tuck Case No. 03-111. Available at SSRN.

[^11]: Frank J. Fabozzi, and Harry M. Markowitz (eds). "Chapter 10 - Tracking Error and Common Stock Portfolio Management". Equity Valuation and Portfolio Management. John Wiley & Sons. © 2011. ISBN 9780470929919

[^12]:

[^13]: Residual error, uncorrelated with the market return. Also referred to as *unsystematic risk*, company-specific risk, company-unique risk, or idiosyncratic risk. Ref: Fabozzi, et al. "Chapter 14.5.1 Decomposition of Total Risk".

[^14]: From forum member camontgo, via PM.

[^15]: The residual is the difference between the actual value of the dependent variable for each sample and the estimate of the dependent variable given by the regression equation. Basically, it is the error in the regression estimate of the sample value. The regression is a "least squares" optimization, which means that the intercept and factor loadings are chosen to minimize the squared sum of all the residuals. (From forum member camontgo, via PM.)

[^16]:

[^17]: E. Fama and K. French, "Common Risk Factors in the Returns on Stocks and Bonds," Journal of Financial Economics 33, 3-56 (1993).

[^18]: [Goodness of fit](https://www.bogleheads.org/wiki/wikipedia%3AGoodness_of_fit), [Coefficient of determination](https://www.bogleheads.org/wiki/wikipedia%3ACoefficient_of_determination), from Wikipedia.

[^19]: General guidance on acceptable ranges of R² cannot be recommended. See: [What's a good value for R-squared?](https://www.duke.edu/~rnau/rsquared.htm), from Duke University.

[^20]: [How to get Fama-French EAFE Factors, with results](https://www.bogleheads.org/forum/viewtopic.php?p=1490193).

[^21]:

[^22]: [How to get Fama-French EAFE Factors, with results](https://www.bogleheads.org/forum/viewtopic.php?t=102393).
