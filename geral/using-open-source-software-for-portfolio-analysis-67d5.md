---
titulo: "Using open source software for portfolio analysis"
fonte: "https://www.bogleheads.org/wiki/Using_open_source_software_for_portfolio_analysis"
revisado_em: "2026-04-23"
licenca: "CC BY-SA 4.0"
categorias: ["financial theory", "portfolios"]
---

# Using open source software for portfolio analysis

**Aviso (notice):** This article is coordinated with our sister Canadian wiki, [finiki, the Canadian financial Wiki](https://www.bogleheads.org/wiki/finiki%3AMain_Page). See: [Using open source software for portfolio analysis (finiki)](https://www.bogleheads.org/wiki/finiki%3A_Using_open_source_software_for_portfolio_analysis). Ongoing collaboration is in [\[Wiki\] - Using open-source software for portfolio analysis](https://www.bogleheads.org/forum/viewtopic.php?t=115466).

**Using open source software for portfolio analysis** is a compilation of open source software used to analyze portfolios. Topics covered include regression analysis, Monte Carlo simulation, and other statistical methods.

## GnuCash

*Ver tambem: [GnuCash](../geral/gnucash-6101.md)*

GnuCash is a free and open-source personal and business accounting software that uses professional accounting principles (double entry accounting), but it is simple to use.

## R

[R](https://www.r-project.org/about.html) is a language and environment for statistical computing and graphics.[RStudio](https://www.rstudio.com/ide/) is the free and open source integrated development environment (IDE) for *R*.

R has many packages available at [CRAN Task Views](https://cran.r-project.org/web/views/). There is a page for [finance](https://cran.r-project.org/web/views/Finance.html) that lists the available packages.

In the examples below, view the source code by clicking on the show/hide link of the title bar.

### Asset correlation

Create a correlation matrix among 4 different funds. A matrix containing the correlations among the four funds, along with a set of plots is displayed.

The source code is available on [finiki](https://www.bogleheads.org/wiki/finiki%3AMain_Page): [Asset allocation](https://www.bogleheads.org/wiki/finiki%3AUsing_open_source_software_for_portfolio_analysis)

### Bond market simulation

Bogleheads forum member linuxizer has developed a preliminary bond market simulator in *R*.

- [maRketSim - Bond market simulation in R](https://www.bogleheads.org/forum/viewtopic.php?t=79874), in the Bogleheads forum.
- Package info: [CRAN - Package maRketSim](https://cran.r-project.org/web/packages/maRketSim/index.html), from [CRAN](https://cran.r-project.org/), The Comprehensive R Archive Network. The reference manual can be found on this page.
- Working examples: [maRketSim: maRketSim market simulator for R](https://rdrr.io/cran/maRketSim/man/maRketSim-package.html), from [rdrr.io](https://rdrr.io/), the R documentation repository.

### Downloading fund data

Bogleheads forum member camontgo has written a script to import fund data from Yahoo! Finance.

See: [Downloading a Batch of Returns Using Yahoo! Finance](https://www.calculatinginvestor.com/2013/09/19/downloading-batch-returns/), from [The Calculating Investor](https://www.calculatinginvestor.com/)

### Multifactor regression

*Ver tambem: [Fama-French three-factor model analysis](../geral/fama-french-three-factor-model-analysis-0526.md)*

*R* is the preferred tool for performing multifactor regression analysis; a number of scripts are available in the referenced article under ["R"](../geral/fama-french-three-factor-model-analysis-0526.md).

### Risk parity strategy using 3x leveraged ETFs

**Aviso (warning):** This script is intended for *investing enthusiasts* who intentionally deviate from a total market approach. The ability, willingness, and need to take this additional risk is understood. Please ask in the forum for advice.

This script is a companion to [HEDGEFUNDIE's excellent adventure \[risk parity strategy using 3x leveraged ETFs\]](https://www.bogleheads.org/forum/viewtopic.php?t=272007).

Steps to make it work:[^1]

1.  Install R (and Rstudio).
2.  Download all the files from [this link](https://drive.google.com/drive/folders/1SKLGLJ_Vx5MVxYZWb2hmu-znYAaJkf9p) to the same folder--do not change any file names.
3.  Open the script, make sure your working directory is the folder with all the files and install the required packages at the top of the script.

You should be able to reproduce the chart in [this forum post](https://www.bogleheads.org/forum/viewtopic.php?p=4563013#p4563013) and the table in the second post down from there.

### Statistical distribution moments, value at risk

Plot the 2nd (variance), 3rd (skewness), and 4th (kurtosis) statistical distribution moments of a fund. Additionally, examples of Value At Risk (VaR) are shown. The plots can be seen in the following forum post: [Re: Risk = ??](https://www.financialwisdomforum.org/forum/viewtopic.php?p=507058#p507058) and [Re: Risk = ??](https://www.financialwisdomforum.org/forum/viewtopic.php?p=507141#p507141) in the [Financial Wisdom Forum](https://www.financialwisdomforum.org/forum/index.php)

The source code is available on [finiki](https://www.bogleheads.org/wiki/finiki%3AMain_Page): [Statistical distribution moments, value at risk](https://www.bogleheads.org/wiki/finiki%3AUsing_open_source_software_for_portfolio_analysis)

## MATLAB clones

MATLAB® (MATrix LABoratory) is a high-level language and interactive environment for numerical computation, visualization, and programming. It is neither open source nor free. However, it's an industry standard and open source clones have been developed which strive to emulate MATLAB functionality.[^2]

Below are examples which run in [Octave](https://www.gnu.org/software/octave/) or MATLAB. Bogleheads forum member camontgo developed and maintains this code at [The Calculating Investor](https://www.calculatinginvestor.com/).

### Efficient frontier (mean-variance optimization)

This is a three-part series which calculates the efficient frontier for a set of securities.[^3] These efficient frontier calculations are not very practical. The results are too sensitive to small changes in the inputs, but it is educational since a lot of financial theory builds on some of the ideas underlying Markowitz.[^4]

- Calculating the Efficient Frontier: [Part 1](https://www.calculatinginvestor.com/2011/06/07/efficient-frontier-1/), [Part 2](https://www.calculatinginvestor.com/2011/06/14/efficient-frontier-part-2/), [Part 3](https://www.calculatiginvestor.com/2011/06/21/efficient-frontier-3/), from [The Calculating Investor](https://www.calculatinginvestor.com/)

### Rebalancing bonus

This is a replication of an analysis by [William Bernstein](../geral/william-bernstein-67f8.md) which performs a Monte Carlo analysis of two portfolios to determine the *rebalancing bonus*. This simulation adds some math which allows simulation of rebalancing with correlated assets. Bernstein's original analysis assumed no correlation.[^5]

- [Will I Get a Rebalancing Bonus in my Portfolio?](https://www.calculatinginvestor.com/2011/03/21/rebalancing-bonus/), from [The Calculating Investor](https://www.calculatinginvestor.com/)

### Market timing

In 1975, Nobel laureate [William F. Sharpe](../geral/william-f-sharpe-bf3b.md) published a study titled "Likely Gains from Market Timing". In this paper, Sharpe reportedly found that a market timer who switches between 100% stocks and 100% T-bills on an annual basis must be correct about 74% of the time (on average) to beat the market.[^6]

This Monte Carlo simulation uses a simple market timing strategy to determine the market timing accuracy required to outperform buy-and-hold. A comparison of market timing to buy-and-hold in terms of both total returns and risk-adjusted returns (measured by the Sharpe Ratio) is performed. The analysis shows that a surprisingly high (and unlikely) degree of accuracy is necessary to beat the market return through market timing.[^7]

- [Market Timing: How good is good enough?](https://www.calculatinginvestor.com/2011/02/21/market-timing/), from [The Calculating Investor](https://www.calculatinginvestor.com/)

The factor data is obtained from the [Kenneth R. French - Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html), under [Fama/French Factors](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/F-F_Research_Data_Factors.zip) (direct link). Be sure to remove the file headers and the extra data sets (starting around row 1046). Save the file as F-F_Factors_annual.txt.

This simulation takes a long time to run. To start, reduce the number of iterations from 10,000 to a lower number (such as 100) and ensure that the analysis is functioning correctly.

## Python

[Python](https://www.python.org/) is a rapid development scripting language that is suitable for many tasks. Using add in libraries like [NumPy](https://www.numpy.org/) and [pandas](https://pandas.pydata.org/) make it easy to do financial analysis. There are many [IDEs](https://wiki.python.org/moin/IntegratedDevelopmentEnvironments)

The asset correlation analysis described [above](#Asset_correlation "wikilink") is available in Python. See [finiki](https://www.bogleheads.org/wiki/finiki%3AUsing_open_source_software_for_portfolio_analysis) for the source code.

Forum member AlohaJoe has written several scripts:[^8]

- [See if using CAPE10 to market time rebalancing makes a difference when using monthly data](https://github.com/hoostus/prime-harvesting/blob/master/CAPE10%20Rebalancing%20(Monthly).ipynb)
- [Build a bond fund simulator that allows me to simulate historical performance of bonds](https://github.com/hoostus/prime-harvesting/blob/master/Bond%20Fund%20Simulator.ipynb)
- [Extend that to do the same for Japanese government bonds, to see how bonds outside the US have performed](https://github.com/hoostus/prime-harvesting/blob/master/Monthly%20Bond%20Fund%20Simulator%20%5BJapan%5D.ipynb)
- [Compare 18 different withdrawal strategies in retirement](https://github.com/hoostus/prime-harvesting/blob/master/WER%20Comparisons.ipynb)
- [Compare 8 different "harvesting" strategies during retirement](https://github.com/hoostus/prime-harvesting/blob/master/WER%20Comparisons%20%5BHarvest%20Strategies%5D.ipynb)
- [Compare the relative importance of early "bad returns" and "high inflation" on retirement](https://github.com/hoostus/prime-harvesting/blob/master/Sequence%20Risk.ipynb)
- [Calculate safe withdrawal rates in Japan for various portfolio allocations](https://github.com/hoostus/prime-harvesting/blob/master/Japan%20SWRs.ipynb)
- [Compare various income smoothing strategies in retirement](https://github.com/hoostus/prime-harvesting/blob/master/Income%20Smoothing.ipynb)
- [Calculate how many months of gains are wiped out by various market corrections](https://github.com/hoostus/prime-harvesting/blob/master/Fall%20from%20higher.ipynb)

Additional Python code and techniques, such as extracting Yahoo financial info from Yahoo!, can be found in this [Anyone use Python to analyze their finances?](https://www.bogleheads.org/forum/viewtopic.php?t=218403).

### I savings bonds

Forum member AnonJohn, with modifications by several members, has developed a script which creates a spreadsheet containing helpful [I-Bond](../regras-eua/i-savings-bonds-38b9.md) information, such as keeping track of penalty amounts and interest rates.

The script inputs a spreadsheet containing the bonds' issue data and price. It scrapes rates directly from the Treasury website, so (until that changes format) there is no need for manual updating. This is more convenient than a complex spreadsheet and more complete than the Treasury tool.

Source code and support are available in [Yet another I-bond calculator (python)](https://www.bogleheads.org/forum/viewtopic.php?t=409014)

### Lakshmi

Lakshmi is an open source Python project library inspired by the [Bogleheads investment philosophy](../geral/bogleheads-investment-philosophy-87f0.md) with a Command Line Interpreter (CLI) interface.[^9] The library, along with comprehensive documentation, is available at [PyPi](https://pypi.org/project/lakshmi/).

Features include:[^10]

- Specify and track asset allocation across accounts.
- Ability to add/edit/delete accounts and assets (funds, stocks, ETFs, etc.) inside those accounts. The market value of these assets is automatically updated.
- Support for running what-if scenarios to see how it impacts the overall asset allocation.
- Suggests which funds to allocate new money to (or withdraw money from) to keep the actual asset allocation close to the desired asset allocation.
- Suggests how to rebalance the funds in a given account to bring the actual asset allocation close to the desired asset allocation.
- Ability to track portfolio performance \[<https://www.investopedia.com/terms/i/irr.asp#>:~:text=The%20internal%20rate%20of%20return,a%20discounted%20cash%20flow%20analysis. IRR\] (Internal Rate of Return) and cash flows.
- Supports manual assets, assets with ticker, Vanguard funds (that don't have associated ticker symbols), [EE Bonds](../regras-eua/ee-savings-bonds-7219.md) and [I Bonds](../regras-eua/i-savings-bonds-38b9.md).
- Listing current values of assets, asset allocation and asset location.
- Tracking of tax-lot information for assets.
- Analysis of portfolio to identify if there is need to rebalance or if there are losses that can be [tax loss harvested](../regras-eua/tax-loss-harvesting-2520.md).

Source is available on [GitHub](https://github.com/sarvjeets/lakshmi).

### Okama

Okama is an open source Python package with portfolio analyzing & optimization tools. The main difference with many other projects is that okama goes with free historical data for many markets (NYSE, NASDAQ, LSE, European stock exchanges etc.).[^11]

Portfolios can include securities with different currencies. All portfolio properties are adjusted to the base currency.

- Okama on GitHub: <https://github.com/mbk-dev/okama>
- Documentation on *Read The Docs*: <https://okama.readthedocs.io>

The main features of the project:

- Investment portfolio constrained Markowitz Mean-Variance Analysis (MVA) and optimization
- Rebalanced portfolio optimization with constraints (multi-period Efficient Frontier)
- Monte Carlo Simulations for financial assets and investment portfolios
- Popular risk metrics: VAR, CVaR, semi-deviation, variance and drawdowns
- Forecasting models according to normal and lognormal distribution
- Testing distribution on historical data
- Dividend yield and other dividend indicators for stocks
- Backtesting and comparing historical performance of broad range of assets and indexes in multiple currencies
- Methods to track the performance of index funds (ETF) and compare them with benchmarks
- Main macroeconomic indicators: inflation, central banks rates
- Matplotlib visualization scripts for the Efficient Frontier, Transition map and assets risk / return performance

### TSP share prices for Quicken

Forum member Simbilis has written a Python script which will scrape the [Thrift Savings Plan](../regras-eua/thrift-savings-plan-f544.md) website to extract a CSV (Comma Separated Value) file which can be imported into Quicken.

Ongoing support and discussion can be found in [TSP share prices for Quicken](https://www.bogleheads.org/forum/viewtopic.php?t=108388).

## LibreOffice

*Ver tambem: [Using a spreadsheet to maintain a portfolio](../meta/using-a-spreadsheet-to-maintain-a-portfolio-3fe9.md)*

*Ver tambem:*

[LibreOffice](https://www.libreoffice.org/) is a Microsoft Office replacement. Spreadsheets are probably the most used financial analysis software.

## Notes

## See also

- [Fama-French three-factor model analysis](../geral/fama-french-three-factor-model-analysis-0526.md)
- [Using open source software for portfolio analysis](https://www.bogleheads.org/wiki/finiki%3A_Using_open_source_software_for_portfolio_analysis) (finiki)

## References

## External links

- [The R Project for Statistical Computing](https://www.r-project.org/)
- [RStudio](https://www.rstudio.com/)
- [MATLAB - The Language of Technical Computing](https://www.mathworks.com/products/matlab/index.html?nocookie=true)
- [MATLAB (on Wikipedia)](https://www.bogleheads.org/wiki/wikipedia%3AMATLAB)
- [Matlab Clones](https://www.dspguru.com/dsp/links/matlab-clones)
- [GNU Octave](https://www.gnu.org/software/octave/)

[^1]: [Re: HEDGEFUNDIE's excellent adventure \[risk parity strategy using 3x leveraged ETFs](https://www.bogleheads.org/forum/viewtopic.php?p=4561704)\]

[^2]: See [Matlab Clones](https://www.dspguru.com/dsp/links/matlab-clones) for a detailed overview.

[^3]: The example covariance matrix could be replaced with a real covariance matrix. For example, the R-script for downloading Yahoo Finance returns could be used to get returns for a set of assets, and the covariance matrix could be calculated and used as the input to these scripts...though the scaling would probably need to be changed.

[^4]: camontgo PM to LadyGeek.

[^5]:

[^6]: [Market Timing: How good is good enough?](https://www.calculatinginvestor.com/2011/02/21/market-timing/), from [The Calculating Investor](https://www.calculatinginvestor.com/)

[^7]:

[^8]: [Re: Anyone use Python to analyze their finances?](https://www.bogleheads.org/forum/viewtopic.php?p=3366521)

[^9]: Lakshmi (meaning "She who leads to one's goal") is one of the principal goddesses in Hinduism. She is the goddess of wealth, fortune, power, health, love, beauty, joy and prosperity. Source: [Lakshmi project description](https://pypi.org/project/lakshmi/), July 4, 2023

[^10]: [Lakshmi project description](https://pypi.org/project/lakshmi/), July 4, 2023

[^11]: [Re: \[Wiki\] - Using open-source software for portfolio analysis](https://www.bogleheads.org/forum/viewtopic.php?p=6241783)
