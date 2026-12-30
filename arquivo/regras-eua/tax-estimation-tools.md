---
titulo: "Tax estimation tools"
fonte: "https://www.bogleheads.org/wiki/Tax_estimation_tools"
revisado_em: "2026-11-29"
licenca: "CC BY-SA 4.0"
uso_no_brasil: "nao"
categorias: ["tax considerations"]
---

# Tax estimation tools

> **Arquivo:** conteúdo específico de outro país ou sem uso direto no Brasil. Não aplique a residente no Brasil.

**Tax estimation tools** discusses several popular tax estimation tools, primarily for use *during* the current tax year, to help taxpayers choose the one(s) that will cover their situation best.

No attempt has been made to verify that all calculations in all tools are correct, although these are all popular enough that, at least for the ones with a convenient feedback path, any egregious errors are usually found and fixed quickly. Some places in which last year's tax law is still used may be noted in the [Limitations](#Limitations) section.

## Commercial tax software

Tax software intended for sale to the consumer (not tax professionals; e.g., the ones reviewed at [The Best Tax Software \| PCMag](https://www.pcmag.com/picks/the-best-tax-software)) to produce an official tax return is usually not available until November or December of the current tax year (and even then only in partial form). These programs may, however, include a ["What If...?" worksheet](https://www.bogleheads.org/forum/viewtopic.php?p=3492987#p3492987) (or similar name) available to estimate the succeeding tax year's situation. If such a program produced a correct tax return for the previous tax year, then the "What if...?" feature will likely produce a reasonable estimate for the current tax year, assuming no significant changes in the taxpayers' situations.

If the tax software does not provide a "What if...?" feature, a simple and effective way to estimate taxes for the following year is to use the current year's return modified with the planned changes. There is no need to purchase new software.

- Make a copy of your current year's return and save it as a new filename.
- Modify tax forms as necessary with the planned changes.
- Adjust withheld taxes to minimize the amount due.
- Create different scenarios by saving the returns with different filenames.

### Example - high medical expenses

For example, you unexpectedly move into a skilled nursing facility. Expenses for skilled nursing facilities are qualified medical expenses. Enter the planned expenses on Form 1040 Schedule A. In this situation, your expenses far exceed the 7.5% AGI (Adjusted Gross Income) threshold (for 2021).[^1]

You have a choice of taxable investments, savings, and a [traditional IRA](traditional-ira.md) to fund these expenses. Since you are over the age of 73, you are already receiving a [Required Minimum Distribution](required-minimum-distribution.md) (RMD). The IRA distribution is taxable income reported on IRS Form 1099-R.

What if... you could take those IRA distributions with little or no impact to your taxes?

Modify Form 1099-R Box 1 (Gross distribution) and Box 2a (Taxable amount) with the amount of the planned medical expenses. In this example, the medical expenses exceed the RMD and you are withholding a percentage of taxes based on the withdrawal amount.

The tax software now shows a large refund because the AGI dropped. To avoid a large refund, modify Form 1099-R Box 4 (Federal Income Tax Withheld) and reduce the amount until the refund is close to zero. It is possible that you may not need to have *any* taxes withheld, which would make this a tax-free withdrawal.

You can then modify your planned IRA distribution with the new amounts.

## Free tax estimation software

Some popular free alternatives to the above programs are listed below in alphabetical order across the page. These programs don't claim to produce an official tax return, but can help with tax planning during the year if they cover a taxpayer's situation. No attempt has been made to rank them, because any overall rank is less important than how they fit an individual's situation.

  
blank = not supported by the tool

X = Separate income line item or calculation fully supported

1 = Income lumpable with another entry or credit entry allowed but not calculated

2 = Tool allows more detail (e.g., full Schedule C) than needed for most tax estimation calculations

### Program links and support

- [CoTaxAide](https://cotaxaide.org/tools/Estimated%20Tax%20Worksheet.html) This tool is in the process of being updated. For corrections and suggestions, email <core.webmaster0@gmail.com>
- [Dinkytown Tax Calculator](https://www.dinkytown.net/java/1040-tax-calculator.html) For corrections and suggestions, see [Questions and Feedback](https://www.dinkytown.net/money/feedback.html)
- [Excel1040](https://sites.google.com/view/incometaxspreadsheet/home/download?authuser=0) For corrections and suggestions, email <IncomeTaxSpreadsheet@gmail.com>
- [IRSCalc](https://www.irscalculators.com/tax-calculator)
- [Toolbox](https://www.bogleheads.org/wiki/Tools_and_calculators#Personal_finance_toolbox) For corrections and suggestions, post in [Case Study Spreadsheet updates](https://forum.mrmoneymustache.com/forum-information-faqs/case-study-spreadsheet-updates/).

Online tools such as [Mortgagecalculator](https://www.mortgagecalculator.org/calcs/1040-calculator.php) and [AARP's 1040 Tax Calculator](https://www.aarp.org/money/taxes/1040_tax_calculator.html) appear to be licensed versions of the Dinkytown program linked above, with the Dinkytown version being updated more frequently and thus recommended over the licensed versions.

### By filing status

**Filing Status**

| Status | CoTaxAide | Dinkytown | Excel1040 | IRSCalc | Toolbox |
|---|---|---|---|---|---|
| Single | X | X | X | X | X |
| Married Filing Jointly | X | X | X | X | X |
| Head Of Household | X | X | X | X | X |
| Qualified Surviving Spouse | X | X | X | | X |
| Married Filing Separately | X | X | X | X | |

### By income

**Income**

| Item | CoTaxAide | Dinkytown | Excel1040 | IRSCalc | Toolbox |
|---|---|---|---|---|---|
| Salary/wages (W-2 income) | X | X | X | X | X |
| Taxable scholarships | X | 1 | 1 | 1 | 1 |
| Taxable interest | X | X | X | 1 | X |
| Tax-exempt interest | X | X | X | | X |
| [Non-qualified dividends](non-qualified-dividends.md) | X | X | X | 1 | X |
| [Qualified dividends](qualified-dividend.md) | X | X | X | 1 | X |
| Section 199A (REIT) dividends | X | | X | | X |
| [Capital gain distributions](capital-gains-distribution.md) | 1 | 1 | X | 1 | 1 |
| Taxable state refund | 1 | X | X | 1 | 1 |
| Alimony received (if taxable) | X | X | X | 1 | X |
| Business income/loss | X | X | 2 | X | X |
| t[IRA](individual-retirement-arrangement.md)/t[401k](401-k.md)/etc. distribution | X | X | X | 1 | X |
| Pension/annuity taxable amt. | X | X | X | 1 | X |
| Short term cap gain/loss | X | X | X | 1 | X |
| Long term cap gain/loss | X | X | X | X | X |
| Short term cap loss carryover | | | X | | X |
| Long term cap loss carryover | | | X | | X |
| Rental income | 1 | X | 2 | 1 | X |
| Farm income/loss | | X | X | | |
| Unemployment compensation | X | X | X | 1 | X |
| Other income | X | X | 2 | 1 | X |
| [Social Security](social-security.md)/RRB | X | X | X | X | X |

### By adjustments to income

**Adjustments to Income**

| Item | CoTaxAide | Dinkytown | Excel1040 | IRSCalc | Toolbox |
|---|---|---|---|---|---|
| Educator expenses | X | X | X | 1 | 1 |
| Employee business expense | | X | X | 1 | 1 |
| [HSA](health-savings-account.md) deduction | X | X | X | 1 | X |
| 1/2 Self-employment tax | X | X | X | | X |
| Self-employed [SEP](sep.md), etc. | X | X | X | 1 | X |
| Self-employed health insur. | X | X | X | 1 | X |
| Penalty on early withdrawal of savings | X | X | X | 1 | 1 |
| Alimony paid | X | X | X | 1 | 1 |
| [IRA](individual-retirement-arrangement.md) deduction | X | X | X | 1 | 1 |
| Student loan interest | X | X | X | 1 | X |
| Other | X | 1 | 2 | 1 | X |

### By deductions

**Deductions**

| Item | CoTaxAide | Dinkytown | Excel1040 | IRSCalc | Toolbox |
|---|---|---|---|---|---|
| Std. deduct. based on age | X | X | X | X | X |
| Std. deduct. if blind | X | X | X | | X |
| Itemized deductions | X | X | X | | X |
| Medical expenses | X | X | X | | X |
| State and local taxes | X | X | X | | X |
| Mortgage interest | X | X | X | | X |
| Charitable itemized | X | X | X | | X |
| QBI deduction | X | | X | | X |

Some programs provide only a place for the user to enter a line item value for a particular "additional tax" or "credit" that, in a real return, is a calculated value.

For those situations, that cell is left blank because the program isn't adding any value for the user.

### By additional taxes

**Additional Taxes**

| Item | CoTaxAide | Dinkytown | Excel1040 | IRSCalc | Toolbox |
|---|---|---|---|---|---|
| Alternative Minimum Tax | | | X | | X |
| Advance Premium Tax Credit repayment | | | X | | X |
| Self-employment tax | X | X | X | | X |
| [Medicare](medicare.md) tax surtax | | X | X | | X |
| [Net Investment Interest Tax (NIIT)](aca-net-investment-income-tax.md) | | X | X | X | X |

### By tax credits

**Credits**

| Item | CoTaxAide | Dinkytown | Excel1040 | IRSCalc | Toolbox |
|---|---|---|---|---|---|
| Foreign Tax Credit | 2 | X | X | | X |
| Child and dependent care credit | X | | X | | X |
| Education credits | X | | X | | X |
| [Saver's credit](saver-s-credit.md) | X | | X | | X |
| [Child Tax Credit](https://www.irs.gov/credits-deductions/individuals/child-tax-credit) | X | | X | X | X |
| Residential energy credit | X | X | 1 | | 1 |
| Other non-refundable credits | X | X | X | | X |
| Earned Income Tax Credit | X | | X | | X |
| Additional Child Tax Credit | X | | X | | X |
| American Opportunity Credit | X | | X | | X |
| Net Premium Tax Credit | | | X | | X |
| Other refundable credits | X | | X | | |

### Other features

**Other Features**

| Item | CoTaxAide | Dinkytown | Excel1040 | IRSCalc | Toolbox |
|---|---|---|---|---|---|
| Automated marginal rate chart | | | | | X |
| Determine if estimated payments are needed | X | | | | |
| Includes [IRMAA](income-related-monthly-adjustment-amount-irmaa.md) estimates | | | | | X |
| Shows calculation details | | X | X | | X |
| Simplified method for pension | | | X | | |
| State tax estimate | | | | X | X |
| Suggests W-4 entries | | | | | X |

### Latest tax year available

This section notes the latest tax year covered by the tools. Earlier tax years may also be available. Current as of 16-Nov-2026.

**Latest tax year available**

| CoTaxAide | Dinkytown | Excel1040 | IRSCalc | Toolbox |
|---|---|---|---|---|
| Currently unavailable | 2026 | 2026 | 2026 | 2027 |

## External links

- [Tax estimation tools](https://www.bogleheads.org/forum/viewtopic.php?t=379872)

[^1]: Once you exceed the AGI threshold, you should include *all* medical expenses, such as doctor visits and pharmacy prescriptions.
