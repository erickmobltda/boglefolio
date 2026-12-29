---
titulo: "Currency risk for non-US investors"
fonte: "https://www.bogleheads.org/wiki/Currency_risk_for_non-US_investors"
revisado_em: "2026-08-25"
licenca: "CC BY-SA 4.0"
categorias: ["non-us domiciles"]
---

# Currency risk for non-US investors

**Currency risk for non-US investors** looks at how currency risk affects **non-US investors**, whether to protect against it, and if so then how and when, and the reasons why the performance over time of a given index [exchange-traded fund](https://www.bogleheads.org/wiki/wikipedia%3AExchange-traded_fund) (ETF) often appears to differ from the performance of the index it tracks.

## Currency risk

*Ver tambem: [Non-US investors and ETF currencies](../fora-dos-eua/non-us-investors-and-etf-currencies-5db5.md)*

Currency risk is the way varying currency exchange rates affect your returns from investing in foreign assets. If your home currency weakens, that is, if it falls relative to the currency of the assets, then these investments become worth more of your home currency. However, if your home currency strengthens, these investments effectively lose value.

It is important to uncover only the *real* currency risk. For example, for an Ireland domiciled ETF traded in Euros (EUR) but holding only US stocks, the primary currency risk is between only your local currency and US dollars (USD).[^1] That is, it is *the currency of the assets that the ETF holds*, not the ETF's trading or denomination currency, that matters most. Even though it is traded in EUR, the largest currency exposure a UK investor using this ETF has is from the USD to Sterling (GBP) exchange rate. For a Bulgarian investor, it is USD to Bulgarian Lev (BGN). For a Norwegian investor, USD to Norwegian Krone (NOK). And so on.

## Investor returns on foreign assets

If you hold foreign assets, your return is the sum of

- the return of the underlying assets, and
- any gain or loss in the exchange rate between your home currency and the currency (or currencies) of the foreign assets.

To understand this, imagine an ETF that holds nothing but USD actual physical cash, in a large vault of US dollar banknotes somewhere. This ETF is denominated in, and trades in, EUR. Suppose your home currency is EUR, and you buy €100 worth of shares. Over time, the USD strengthens relative to the EUR by 5%. Your holding is now worth €105, even though the assets the ETF holds have not changed in USD terms.

Now, imagine replacing the physical USD cash in this ETF with US stocks, denominated in USD and tracking the [S&P 500 index](../geral/s-p-500-index-8b8b.md). After this, your returns will be the return on the stocks, but with the additional component of currency gain (or loss) between the USD and the EUR. If the S&P 500 rises by 10% and the USD rises by 5% relative to the EUR, you will see a 15.5% gain.[^2] Or, if the S&P 500 falls by 10% but the USD rises by 5% relative to the EUR, this exchange rate variation cushions the stock fall for you, so that you would see only a 5.5% loss.

In the worst case, losses combine. For example, a 10% fall in the S&P 500 along with a 5% rise in the value of the EUR relative to the USD (or a 5% fall in the value of the USD relative to the EUR; they are the same thing) registers for you as a 14.5% loss. Compare to a 10% loss registered by a USD investor.

Where an ETF contains assets from more than one foreign country, the currency risk and return is between your home currency and the currency of those other countries, in proportion to the ETF assets held in those countries. For example, if 60% of an all-world index ETF is US stocks, then 60% of the currency risk (and currency gain or loss) is between your home currency and the USD.

## Reducing or eliminating currency risk

A fund or ETF may choose to "hedge" currency risk for investors.[^3] Currency hedging means factoring out the exchange rate part of the return, so that you receive only the pure percentage return from the assets the fund or ETF holds. However, currency risk is not intrinsically a *bad* thing; risk can bring reward. Because there is a cost to currency hedging, a currency hedged fund will usually have a slightly higher annual [expense ratio](https://www.bogleheads.org/wiki/Expense_ratio) (TER) than an equivalent unhedged fund.

For [stocks](../geral/stock-basics-a237.md), the general consensus is that unhedged funds are the most appropriate choice. The market for goods and services is somewhat global. For example, a UK car manufacturer might use parts shipped from the EU. If the GBP strengthens, EUR investors holding shares in that UK company could expect their shares to lose value in EUR terms. However, the parts the UK manufacturer uses to produce cars are now cheaper as a result of the GBP becoming stronger, so the UK car manufacturer may become more profitable. This can prevent the shares falling in EUR terms as much as might be expected.

For [bonds](../fora-dos-eua/bond-basics-for-non-us-investors-1412.md) however, hedging is usually preferred. The return on bonds is generally lower than for stocks, making exchange rate fluctuations proportionally more disruptive, and although the bond market itself is global, the [stocks example](#stocks_example "wikilink") above of exchange rate fluctuations somewhat balancing out does not apply.

If home country bonds are not a good option, and there is no bond fund that holds foreign bonds but is hedged to local currency, then an unhedged global bond ETF is probably your best option. One exception to this would be where either your home currency is pegged to another currency, perhaps USD, or where you will spend in another currency. In those cases, hedging to the USD or to the currency in which the money will be spent is appropriate.

The mirror image to currency hedging is to hold either a pure [currency ETF](https://www.investopedia.com/terms/c/currency-etf.asp), or the actual foreign currency itself. This will give you just the exchange rate part of the return, and nothing else.

## Comparing non-US domiciled ETF returns with index returns

Stock market indexes are commonly denominated in USD. This makes it confusing to compare the performance of a non-US domiciled ETF that is not denominated in (or not being viewed in) USD with an index that is denominated in USD. A common question is:

> Why is the index up (or down) X%, but my index fund or ETF is up (or down) Y%?

The main factor in the answer to this question will be exchange rate fluctuations. As [shown above](#Investor_returns "wikilink"), the percentage change in a fund or ETF's net asset value over time is the combination of the underlying asset return and any change in the currency exchange rate between the index's currency and the fund or ETF's currency.

To see this in practice, some web sites let you view an ETF's performance in multiple currencies. For example, [VUSA](https://www.justetf.com/uk/etf-profile.html?isin=IE00B3XXRP09) is a Vanguard Ireland domiciled [S&P 500 index](../geral/s-p-500-index-8b8b.md) ETF that is traded in EUR, USD, GBP and CHF. If you view its returns using [justETF](https://www.justetf.com/uk/etf-profile.html?isin=IE00B3XXRP09#chart) in these currencies (use the currency selector pulldown menu at the top right to select the currency), then you will see different percentage returns over time,\<ref group="note\>That is, unless currency exchange rates have been *remarkably* stable over the period that you are viewing.

</ref>

but with the return shown in USD closely matching the return of the S&P 500 index itself over the same period.

There may be other factors besides currency. For example, an [accumulating ETF](../fora-dos-eua/comparison-of-accumulating-etfs-and-distributing-etfs-5f68.md) reinvests dividends, but a distributing one does not. You need to be sure to use the correct pairing when comparing ETFs with either total return or plain indexes. Over a short period however, perhaps six months to a year, the discrepancy across these will generally not exceed 1-2%.

## Notes

## See also

- [Non-US investors and ETF currencies](../fora-dos-eua/non-us-investors-and-etf-currencies-5db5.md)
- [Comparison of accumulating ETFs and distributing ETFs](../fora-dos-eua/comparison-of-accumulating-etfs-and-distributing-etfs-5f68.md)
- [Index funds and ETFs outside of the US](../geral/index-funds-and-etfs-outside-of-the-us-aea1.md)

## External links

- [ETF currency risk: How to handle it](https://www.justetf.com/uk/news/etf/the-effect-of-currencies-on-etfs.html), justETF. Retrieved May 27, 2022.
- [How currency-hedged ETFs protect you from currency risk](https://www.justetf.com/uk/news/etf/why-currency-hedged-etfs-are-rising-in-popularity.html), justETF. Retrieved May 28, 2022.
- [S&P 500](https://en.wikipedia.org/wiki/S%26P_500), from Wikipedia. Retrieved May 28, 2022.

[^1]: There may be secondary currency risk. For example, if the US stocks the fund holds operate in, or sell to, non-USD markets, these stocks themselves carry some internal currency risk. However, this risk is present, and constant, for *all* investors in these stocks, and is unrelated to the fund's denomination or trading currencies.

[^2]: When combining percentages P₁ and P₂, use P₁ + P₂ + (P₁ × P₂). For this example, 0.1 + 0.05 + (0.1 × 0.05) = 0.155, indicating 15.5% gain.

[^3]: Take care not to confuse currency hedging with a [hedge fund](../geral/hedge-fund-aefa.md). A *currency hedged ETF* (or *currency hedged fund*) and a *hedge fund* are two entirely different things.
