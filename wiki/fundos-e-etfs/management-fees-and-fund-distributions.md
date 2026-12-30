---
titulo: "Management fees and fund distributions"
fonte: "https://www.bogleheads.org/wiki/Management_fees_and_fund_distributions"
revisado_em: "2026-11-29"
licenca: "CC BY-SA 4.0"
uso_no_brasil: "conceito"
categorias: ["mutual funds"]
---

# Management fees and fund distributions

> **Uso no Brasil:** o conceito vale, mas os produtos, contas e impostos citados são dos EUA. Para regras e produtos brasileiros, use `brasil/`.

This article describes the overall process for calculating **fund management fees and distributions** to shareholders.

## Management fees

Management fees work the same for both bond and equity funds. At the end of each day a fund’s management fee is calculated with the following equation:[^1]

| | |
|---|---|
| Management fee for the day = | ([Net Asset Value](net-asset-value.md) x Management Fee Rate) |
| | 365 days |

The result of this equation is then booked as a fund expense and a payable each day. The management fee payable is generally paid either monthly or quarterly.

## Distributions to shareholders

Distributions from bond funds (including money market funds) and equity funds differ.

### Bond funds

Typically, bond fund distributions are declared daily and distributed monthly (see some exceptions below). This is why a shareholder that redeems a bond fund mid-month will receive a residual distribution at month end.

Typically, a daily bond fund distribution calculation goes something like this:

| | |
|---|---|
| Per Share Dividend Accrual Payable at Month-End = | ( Accrued Interest for the day + Accretion of Bond Discounts for the day – Amortization of Bond Premiums for the day – Daily Management Fee Accrual for the day – Other Expenses for the day ) |
| | Daily dividend shares |

The Daily Dividend Accrual for bond funds is then booked as a distribution to shareholders and as a payable. The payable is then paid at the end of each month.

This should make sense since the holder of a bond also accrues interest each day.

**Notice:** Some bond funds declare and distribute dividends monthly, such as Vanguard's Short-, Intermediate-, and Long-Term Treasury Index, Short-, Intermediate-, and Long-Term Corporate Bond Index, Mortgage-Backed Securities Index, Total International Bond Index, Emerging Markets Government Bond Index, Core Bond, and Ultra-Short-Term Bond.\
Some bond funds declare and distribute dividends quarterly such as Vanguard's Inflation-Protected Securities Fund and Short-Term Inflation-Protected Securities Index, so their distributions and NAV changes are similar to equity funds (explained [below](#Equity_funds)).

### Equity funds

Equity fund distributions tend to be declared occasionally throughout the year (e.g., quarterly, at year-end, etc.). For both bond funds and equity funds, the fund must pay out at least 98% of its realized net income and/or gains during the year or the fund will be subject to an excise tax (although a few days are granted after the end of the year, which is why Vanguard sometimes pays prior year distributions on January 2 or 3 of the following year. These dividends are usually described as "supplemental dividends"). Funds must also pay out residual net income/gains within 365 days following the close of the fund's year, or be subject to excise tax on that amount as well.

Each year the fund accountants estimate net income and/or gains for the fund trustees. The trustees then approve the distribution. Most times, though, actual net income and/or gains are difficult to accurately determine.

This is mainly due to [REITs](../alternativos/real-estate-investment-trust.md), year-end trading, and foreign holdings. Therefore the fund accountants will often round up their calculations as a cushion against excise tax. This rounding up often results in a return of capital. Generally, funds would rather not make a return of capital distribution, but they'd rather risk that than pay excise taxes.

1099 forms  

Furthermore, accurate 1099s are often not possible until a fund has been audited, its tax return prepared, its tax provision reconciled, and its underlying investment reporting has been received.

However, the inaccuracy of 1099s does not preclude the January 31 deadline for sending out 1099s. This is why amended 1099s are often sent for foreign funds (REIT discrepancies can usually be adjusted for in subsequent periods).

Dividends  

Due to dividends being declared occasionally for equity funds (versus daily for bond funds), residual distributions are not made from equity funds as with bond funds.

This should make sense since the owner of a stock does not accrue dividends each day, but instead dividends are only owed if/when shares are held on the ex-date/record date.

When an equity fund receives a dividend, the fund’s [NAV](net-asset-value.md) increases by that dividend. However, this is not exactly the case for bond funds since they accrue interest daily.

For example, if a fund has a per share NAV of \$10, and it hits an ex-date/record-date to receive a \$1 dividend (per mutual fund share) for an underlying holding, then all things being equal the fund’s per share NAV will be \$11.

If the fund shareholder then redeems his share he will receive \$11/share. If, however, the shareholder waits until the fund trustees declare the distribution of the \$1 realized dividend (all else being equal) and he holds until the fund shares ex-date/record date, but liquidates before receiving the distribution, the shareholder will receive \$10/share plus a \$1 dividend.

## See also

- [Net asset value](net-asset-value.md)

## External links

- [Mgmt fees & distributions: Bond Funds v. Equity Funds](http://www.bogleheads.org/forum/viewtopic.php?f=10&t=108247), forum discussion

[^1]: For a leap year, the divisor would be 366. Management fees are annual, regardless of the number of days in a year. (From troysapp, via PM)
