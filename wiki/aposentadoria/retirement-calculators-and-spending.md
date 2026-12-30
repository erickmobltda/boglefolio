---
titulo: "Retirement calculators and spending"
fonte: "https://www.bogleheads.org/wiki/Retirement_calculators_and_spending"
revisado_em: "2026-03-05"
licenca: "CC BY-SA 4.0"
uso_no_brasil: "conceito"
categorias: ["resources and links", "retirement spending"]
---

# Retirement calculators and spending

> **Uso no Brasil:** o conceito vale, mas os produtos, contas e impostos citados são dos EUA. Para regras e produtos brasileiros, use `brasil/`.

**Wiki notice:** this page is flagged as out of date at the source.

**Retirement calculators and spending** groups retirement calculators by the type(s) of retirement spending models they use. For a detailed discussion about the various types of retirement spending models, refer to the articles in the [Retirement spending](retirement-spending.md) wiki series.

## Introduction

There are many other criteria besides spending that can categorize retirement calculators. Examples include: tax calculation method, asset classes included as investments, Social Security claiming guidance, types of tax-advantaged savings plans, and types of annuities. These tables use only spending model categories, but this does not imply that spending models are any more important than the others.

One of the most important characteristics of a retirement calculator is the method it uses to simulate potential future investment returns. Because this is important, each table has a column listing the method(s) a calculator uses.

### Abbreviations used in the calculator tables

These abbreviations keep the tables compact

Runtime Environment Abbreviations. These indicate how to run a calculator.

- Web = Runs only through a web browser
- Win = Runs only under MS Windows
- Xcel = MS Excel spreadsheet

Calculator Type Abbreviations. These categorize the calculator's approach to estimating future growth in retirement savings.

- Det = Deterministic. The calculator uses fixed, user-selected future stock and bond returns.
- HRet = Historical Returns. The calculator uses historical stock and bond returns as a guide.
- HStr = Historical stress test. The calculator uses historical U.S. stock and bond returns (and sometimes the corresponding inflation) starting from one or more specific years in the past to *Stress Test* the retirement plan for worst case scenarios.
- MC = Monte Carlo. The calculator uses a Monte Carlo model of stock and bond investment returns as a guide.

Initial Retirement Spending Abbreviations. These are the types of spending models that can describe retiree spending at the start of retirement.

- RepR = [Replacement Rate](introduction-to-retirement-spending-models.md)
- STot = [Single Budget](introduction-to-retirement-spending-models.md), total spending only
- SWks = [Single Budget](introduction-to-retirement-spending-models.md), worksheet included
- DTot = [Dual Budget](introduction-to-retirement-spending-models.md), total spending only
- DWks = [Dual Budget](introduction-to-retirement-spending-models.md), worksheet included.
- N/A = Calculator does not let the user independently set spending in retirement.

Spending Model as Retirement Progresses. These are the different methods used for modeling spending.

- [Constant-Real](introduction-to-retirement-spending-models.md) - starts at an amount that is adjusted for yearly inflation.
- [Retirement Stages](introduction-to-retirement-spending-models.md) - two or more different constant or real spending levels.
- [Returns Dependent](introduction-to-retirement-spending-models.md) - spending adjusted depending upon earnings returns.
- [Flexible Spending](introduction-to-retirement-spending-models.md) - two or more spending categories.
- [Life Cycle](introduction-to-retirement-spending-models.md) - spending varies according to stages of life.

## Free retirement calculators

Free online retirement calculators are widely available. As shown in the table below, most of these calculators include only a Constant Real spending model as retirement progresses. For the average retiree this type of spending model offers a less realistic description of spending patterns than the other model types (see discussion in [Constant (real) Spending Models](models-of-spending-as-retirement-progresses.md)).

| Calculator name | Runtime environment | Calculator type | [Initial retirement spending](introduction-to-retirement-spending-models.md) | Spending model as retirement progresses / [Constant real](introduction-to-retirement-spending-models.md) | Spending model as retirement progresses / [Retirement stages](introduction-to-retirement-spending-models.md) | Spending model as retirement progresses / [Returns dependent](introduction-to-retirement-spending-models.md) | Spending model as retirement progresses / [Flexible spending](introduction-to-retirement-spending-models.md) | Spending model as retirement progresses / [Life cycle](introduction-to-retirement-spending-models.md) |
|---|---|---|---|---|---|---|---|---|
| [AARP Retirement Calculator](http://www.aarp.org/work/retirement-planning/retirement_calculator/) | Web | Det | RepR [^1] | **Yes** |   |   |   |   |
| [American Funds Retirement Planning Calculator](https://www.americanfunds.com/retirement/calculator/index.htm) [^2] | Web | Det | RepR | **Yes** |   |   |   |   |
| [AnalyzeNow! Free Retirement Planner](http://www.analyzenow.com/) | Xcel | Det | STot | **Yes** |   | **Yes** [^3] |   |   |
| [Ballpark E\$timate Calculator](https://www.choosetosave.org/ballpark/index.html) [^4] | Web | Det | RepR | **Yes** |   |   |   |   |
| [Crowdsourced FIRE Simulator](http://www.cfiresim.com/input.php) | Web | HRet, Det, MC [^5] | STot | **Yes** | **Yes** | **Yes** | **Yes** |   |
| [ESPlannerBASIC](http://basic.esplanner.com/) | Web | Det | STot [^6] | **Yes** |   |   | **Yes** [^7] | **Yes** |
| [Fidelity Retirement Income Planner](http://personal.fidelity.com/planning/retirement/income_planner.shtml.cvsr) [^8] | Web | MC [^9] | DTot, DWks [^10] | **Yes** | **Yes** [^11] |   | **Yes** |   |
| [Financial Engines](https://www.financialengines.com/FeContent?act=rtwelcome) [^12] | Web | MC | RepR, DWks | **Yes** |   |   |   |   |
| [FINRA Retirement Calculator](https://tools.finra.org/retirement_calculator/) | Web | Det | STot | **Yes** |   |   |   |   |
| [FIRECalc 3.0](http://firecalc.com) | Web | HRet, Det, MC [^13] | STot | **Yes** | **Yes** [^14] | **Yes** | **Yes** [^15] |   |
| [Flexible Retirement Planner](http://www.flexibleretirementplanner.com/index.htm) | Web | MC, Det [^16] | STot, DTot [^17] | **Yes** | **Yes** [^18] | **Yes** | **Yes** |   |
| [Forecaster for Retirement and Estate Planning](http://www.retirementforecaster.com/default.html) | Win | Det, MC | STot | **Yes** |   | **Yes** |   |   |
| [Mainstay Retirement Planner](http://www.mainstaycapital.com/Calculators/RetirementPlan4.html) | Web | Det | STot | **Yes** |   |   |   |   |
| [MarketWatch Retirement Planner](https://www.marketwatch.com/calculator/retirement/retirement-planning-calculator?showsmscrim=true) | Web | Det | RepR, STot | **Yes** |   |   |   |   |
| [Moneychimp M.C. Calculator](http://www.moneychimp.com/articles/volatility/montecarlo.htm) | Web | MC | STot | **Yes** |   |   |   |   |
| [Money-Zine.com Retirement Calculator](http://www.money-zine.com/Calculators/Retirement-Calculators/Retirement-Calculator/) | Web | Det | RepR | **Yes** |   |   |   |   |
| [MSN Money Retirement Planner](http://money.msn.com/retirement/retirement-calculator.aspx) | Web | Det | RepR | **Yes** |   |   |   |   |
| [NewRetirement Simple Retirement Calculator](https://www.newretirement.com/simple-retirement-calculator.aspx) | Web | Det | SWks | **Yes** | **Yes** | **Yes** | **Yes** | **Yes** |
| [Prudential Retirement Planning Calculator](https://www.prudential.com/financial-education/retirement-calculator) | Web | Det | SWks | **Yes** |   |   |   |   |
| [Retiree Portfolio Model](retiree-portfolio-model.md) ([Forum discussion thread](http://www.bogleheads.org/forum/viewtopic.php?f=1&t=97352&p=1405885#p1405885)) | Xcel | Det | STot | **Yes** | **Yes** |   | **Yes** |   |
| \|[Rich, Broke or Dead?](https://engaging-data.com/will-money-last-retire-early) | Web | HRet | STot [^19] | **Yes** |   |   |   |   |
| [Schwab Retirement Savings Calculator](https://www.schwab.com/public/schwab/investing/retirement_and_planning/saving_for_retirement/retirement_calculator) | Web | MC | RepR, STot | **Yes** |   |   |   |   |
| [T. Rowe Price Retirement Income Calculator](https://www3.troweprice.com/ric/ricweb/public/ric.do) [^20] | Web | MC | RepR [^21], STot, SWks | **Yes** |   |   |   |   |
| [TIP\$TER](http://www.prospercuity.com/) | Win, Xcel | HRet, MC [^22] | STot, DTot [^23] | **Yes** |   | **Yes** | **Yes** |   |
| [Total portfolio allocation and withdrawal](total-portfolio-allocation-and-withdrawal.md) - Spreadsheet calculator | Xcel | Det, Hret, MC | N/A | **Yes** | **Yes** | **Yes** | **Yes** | **Yes** |
| [Total portfolio allocation and withdrawal - Online calculator](https://tpawplanner.com/) | Web | Det, HRet, MC | N/A | **Yes** | **Yes** | **Yes** | **Yes** | **Yes** |
| [Ultimate Retirement Calculator](http://financialmentor.com/calculator/best-retirement-calculator) | Web | Det | STot | **Yes** | **Yes** [^24] |   |   |   |
| [U.S. Dept. of Labor Retirement Calculator](http://askebsa.dol.gov/retirementcalculator/UI/general.aspx) | Web | Det | SWks | **Yes** |   |   |   |   |
| [Vanguard Nest Egg Calculator](https://retirementplans.vanguard.com/VGApp/pe/pubeducation/calculators/RetirementNestEggCalc.jsf?cbdForceDomain=false) [^25] | Web | MC | STot | **Yes** |   |   |   |   |
| [Vanguard Retirement Income Calculator](https://retirementplans.vanguard.com/VGApp/pe/pubeducation/calculators/RetirementIncomeCalc.jsf) | Web | Det | RepR [^26] | **Yes** |   |   |   |   |
| [Variable percentage withdrawal](variable-percentage-withdrawal.md) | Xcel | HRet,HStr | N/A |   |   | **Yes** |   |   |
| [Voya Retirement Calculator](https://www.voya.com/tool/orange-money-retirement-calculator#step1) | Web | Det | STot | **Yes** |   |   |   |   |

## Purchased retirement calculators

Most of these retirement calculators have trial versions that you can use before buying them. Sometimes the trial version has restricted capabilities. In other cases the trial version is fully functional, but only works for a limited time period.

| Calculator name | Runtime environment | Calculator type | [Initial retirement spending](introduction-to-retirement-spending-models.md) | Spending model as retirement progresses / [Constant real](introduction-to-retirement-spending-models.md) | Spending model as retirement progresses / [Retirement stages](introduction-to-retirement-spending-models.md) | Spending model as retirement progresses / [Returns dependent](introduction-to-retirement-spending-models.md) | Spending model as retirement progresses / [Flexible spending](introduction-to-retirement-spending-models.md) | Spending model as retirement progresses / [Life cycle](introduction-to-retirement-spending-models.md) |
|---|---|---|---|---|---|---|---|---|
| [AnalyzeNow! Pre & Post Retirement Planner](http://www.analyzenow.com/) | Xcel | Det, HStr [^27] | STot | **Yes** |   |   | **Yes** [^28] |   |
| [eFinPLAN](http://www.efinplan.com/) [^29] | Web | Det, MC | SWks, RepR | **Yes** |   |   | **Yes** [^30] |   |
| [ESPlannerBASIC](https://basic.esplanner.com/) [^31] | Web | Det, MC | STot [^6] | **Yes** |   | **Yes** [^33] | **Yes** [^7] | **Yes** |
| [ESPlanner](http://www.esplanner.com/) | Win | Det | SWks [^35] |   |   | **Yes** | **Yes** [^36] | **Yes** |
| [ESPlannerPLUS](http://www.esplanner.com/) | Win | Det, MC | SWks [^35] |   |   | **Yes** [^33] | **Yes** [^36] | **Yes** |
| [J&L Financial Planner Professional](http://www.jlplanner.com/) [^40] | Win | Det, MC, HRet | SWks [^41] | **Yes** | **Yes** [^42] |   | **Yes** |   |
| [Money Tree: Silver Financial Planner](http://www.moneytree.com/) | Win | Det, MC | SWks, DWks [^43] | **Yes** | **Yes** [^44] | **Yes** [^45] | **Yes** |   |
| [Money Tree: TOTAL Planning Suite](http://www.moneytree.com/) [^46] | Win | Det, MC | SWks | **Yes** | |   | **Yes** |   |
| [Otar Retirement Calculator](http://www.retirementoptimizer.com/) [^47] | Xcel | HRet | SWks | **Yes** |   | **Yes** | **Yes** |   |
| [Pralana Retirement Calculator](https://pralanaretirementcalculator.com/) | Xcel | MC | SWks |   |   |   | **Yes** | **Yes** |
| [ProjectionLab](https://projectionlab.com/) | Web | Det, HRet, HStr, MC | SWks | **Yes** | **Yes** | **Yes** | **Yes** | **Yes** |
| [Real World Retirement (RWR)](http://www.toolsformoney.com/retirement_software.htm) | Xcel | Det, MC | SWks [^48] | **Yes** | **Yes** [^49] |   | **Yes** [^49] |   |
| [Simple Planning Retirement Planner](http://www.simpleplanning.com/) | Xcel | Det | SWks | **Yes** |   |   |   |   |
| [VeriPlan](http://www.myfinancialfreedomplan.com/) | Xcel | Det | SWks | **Yes** |   |   | **Yes** |   |

## External links

- [The Best Retirement Calculators](https://www.caniretireyet.com/the-best-retirement-calculators/), by Darrow Kirkpatrick, October 14, 2021

### Forum discussions

- [Retirement Calculators and Spending Models](https://www.bogleheads.org/forum/viewtopic.php?t=82299), discusses this page
- [Looking for good retirement calculators](https://www.bogleheads.org/forum/viewtopic.php?t=851040)
- [Retirement Calculators?](https://www.bogleheads.org/forum/viewtopic.php?t=15166)
- [Retirement Calculators?](https://www.bogleheads.org/forum/viewtopic.php?t=49115)
- [Retirement Calculators?](https://www.bogleheads.org/forum/viewtopic.php?t=1638)

[^1]: The AARP calculator asks you to categorize your retirement spending into 3 categories relative to your pre-retirement spending lifestyle: Less Expensive, About the Same, or More Expensive. These 3 choices clearly correspond to a Replacement Rate approach.

[^2]: The American Funds calculator has 2 modes: 1) Quick Analysis, and 2) Detailed Analysis. Only the Detailed Analysis mode is described here.

[^3]: The actual method used to adjust spending based on changes in Total Savings and Investment Returns is not well explained.

[^4]: Ballpark E\$timate uses a 2-page worksheet that can be completed either online or printed.

[^5]: It uses the Robert Shiller data (to make it HRet, discussed in the tutorial page <http://www.cfiresim.com/tutorial.html>) and has a Monte Carlo option in the "Investigate" section of the site. However, just like Firecalc, the Monte Carlo simulation is limited to a Mean and STD return, and is applied to the whole portfolio.

[^6]: Use the Conventional Planning mode in ESPlannerBASIC to set a discretionary spending in retirement. In the default Economic Planning mode, the program doesn't allow you to independently set your retirement spending.

[^7]: ESPlannerBASIC allows you to enter up to 4 special expenses that can be started and stopped in arbitrary years.

[^8]: The Fidelity Retirement Income Strategy Evaluator is similar to this program but focuses more on incorporating variable and fixed annuities into your investment mix.

[^9]: Even though Fidelity calls the approach an "Historical Market simulation", the Detailed Methodology document clearly states that a Monte Carlo calculation is used.

[^10]: It is not clear that the Fidelity Retirement Income Planner is capable of distinguishing between Essential and Discretionary spending when it runs the retirement income simulation.

[^11]: Create a Stages of Retirement model by opening the Budget Worksheet and dropping to the "Custom Expenses" box at the very bottom. Click on a "Vary Expense" link to set up a spending stage. Other approaches to setting up stages are also possible.

[^12]: Access to Financial Engines is free through many company retirement plans. Vanguard investors with at least \$50,000 also have free access. Others may need to purchase access. The free version of the Financial Engines tool may not automatically optimize asset allocations for certain investments ([forum reference](http://www.bogleheads.org/forum/viewtopic.php?p=1180928#1180928)).

[^13]: The Monte Carlo capability in FIRECalc 3.0 is limited. Only a mean return and corresponding standard deviation can be entered, and these are applied to the entire investment portfolio.

[^14]: Calculator has an option to use Ty Bernicke’s [Reality Retirement](http://spwfe.fpanet.org:10005/public/Unclassified%20Records/FPA%20Journal%20June%202005%20-%20Reality%20Retirement%20Planning_%20A%20New%20Paradigm%20for%20an%20Old%20Science.pdf) spending model.

[^15]: The Flexible Spending model in FIRECalc 3.0 is limited to only three spending additions or reductions during retirement.

[^16]: The FAQ section at the Flexible Retirement Planner web site explains how to set up a Deterministic calculation.

[^17]: In Flexible or Conservative mode the Flexible Retirement Planner allows spending to fall in a user adjustable range above and below the real spending target. This is effectively the same as creating a Dual Budget model and allowing spending during retirement to be adjusted based on annual investment returns.

[^18]: The FAQ section at the Flexible Retirement Planner web site explains how to set up a Stages of Retirement spending model.

[^19]: Both an "extra income" and "extra expense" can be specified, each with their own start and ending age.

[^20]: The T. Rowe Price calculator can be run in 3 separate modes: 1) Saving for Retirement, 2) Preparing for Retirement, and 3) Living in Retirement. The mode you choose will control which program features are made available in subsequent windows.

[^21]: A Replacement Rate is only available in the *Saving for Retirement* mode. A fixed 75% replacement rate is used.

[^22]: TIP\$TER has 4 choices of Monte Carlo: Normal, Lognormal, Double Lognormal, and randomized resort of Historical Returns. ([forum reference](http://www.bogleheads.org/forum/viewtopic.php?p=1179875#1179875))

[^23]: TIP\$TER actually incorporates 3 retirement budgets: an Absolute Minimum, a Maximum during a Bear Market, and a Minimum during a Bull Market. The documentation explains how to manipulate these entries to simulate a number of spending models. It compares your portfolio against a [TIPS](../renda-fixa/treasury-inflation-protected-security.md) baseline.

[^24]: The Stages of Retirement is limited to the ability to set a single, fixed percentage reduction in retirement spending that is applied periodically every Yes years throughout retirement.

[^25]: The Vanguard Nest Egg Calculator is designed for retired individuals.

[^26]: This Vanguard calculator assumes a fixed Replacement Rate of 85%.

[^27]: The Historical Stress Test calculates performance assuming returns and inflation from 1948 onwards (best case) and from 1965 onwards (worst case).

[^28]: The Pre and Post Retirement Planner allows one special expense for each year in the future. By adding up overlapping special expenses and entering the total for each year, you can implement an arbitrary Flexible Spending model.

[^29]: eFinPLAN calculates a financial plan over your complete lifetime, not just during retirement, and generates an extensive PDF report. Besides showing yearly assets and spending, it also includes recommendations for life and disability insurance amounts. The report includes action checklists for key aspects of an overall financial plan (e.g. estate planning).

[^30]: Accepts data for both limited-duration spending as well as income. Also includes dedicated data entry sheets for education and insurance expenses.

[^31]: For an optional annual fee the ESPlannerBASIC calculator allows access to Monte Carlo and Upside Investing modeling options.

[^33]: ESPlanner software has an Upside Investing mode that creates a spending floor assuming all equity investments are lost. It also shows a higher spending level assuming that equity investments yield good returns.

[^35]: Use the Conventional Planning mode in ESPlanner to set a discretionary spending in retirement. In the default Economic Planning mode, the program doesn't allow you to independently set your retirement spending.

[^36]: ESPlanner has the capability to allow multiple special expenditures with arbitrary duration and starting year.

[^40]: There is also a J&L Retirement Planner, but this software lacks Monte Carlo and Historical Returns analysis capabilities. You can download a trial version of J&L Financial Planner Professional good for 21 days.

[^41]: Rather than supplying the budget worksheet, J&L Financial Planner Pro provides a program window to which you can add any number of budget items and associated costs.

[^42]: An unlimited number of Stages can be created and these can have variable spending.

[^43]: Set up the Dual Budget spending model using the Special Expense Planner worksheet. Silver Financial Planner will actually run Monte Carlo analysis on up to 4 budget levels: Essential, Primary, Secondary and Optional.

[^44]: Set up a Stages model using the Special Expense Planner worksheet.

[^45]: Silver can run either a *Percentage of Assets* or a *Floor & Ceiling* form of Returns Dependent spending.

[^46]: Money Tree's TOTAL Planning Suite is designed for professional Financial Advisors. It generates customizeable client reports that are impressively detailed. The user interface is neat and intuitive.

[^47]: A free Trial Version of the Otar calculator can be downloaded. You need to have Excel 2007 or later to run it properly. The trial version has full functionality except that the starting age is fixed at 55.

[^48]: RWR's base mode is STot, but an optional *Cashflow Projector* module helps you generate a detailed annual spending budget.

[^49]: RWR has both 8 expense entry modules that could be used for variable spending Stages as well as a Manual Annual Input area that can be used to accommodate yearly spending changes.
