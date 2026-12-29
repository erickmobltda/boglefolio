---
titulo: "P/E"
fonte: "https://www.bogleheads.org/wiki/P/E"
revisado_em: "2026-04-11"
licenca: "CC BY-SA 4.0"
uso_no_brasil: "direto"
categorias: ["glossary"]
---

# P/E

For a full discussion, see [Price-to-Earnings (P/E) Ratio: Definition, Formula, and Examples](https://www.investopedia.com/terms/p/price-earningsratio.asp)

The Price/Earnings Ratio (P/E) is a valuation ratio where a company's current share price is divided by its per-share earnings.[^1]

P/E ratio is one of the most widely watched measures of valuation for both the stock market as a whole and for individual stocks. It is sometimes referred to as the "multiple," because it shows how much investors are willing to pay per dollar of earnings. If a company is trading at a P/E of 15, an investor would be paying \$15 for \$1 of earnings.[^1]

## P/E for a public company

**P/E** is a valuation ratio of a company's current share price compared to its per-share earnings. The ratio is calculated as:

``` math
\text{Ratio} = \text{Market value per share} / \text{Earnings per share (EPS)}
```

Investopedia explains:

> For example, if a company is currently trading at \$43 a share and earnings over the last 12 months were \$1.95 per share, the P/E ratio for the stock would be 22.05 (\$43/\$1.95).
>
> EPS is usually from the last four quarters (Trailing P/E), but sometimes it can be taken from the estimates of earnings expected in the next four quarters (Projected or Forward P/E). A third variation uses the sum of the last two actual quarters and the estimates of the next two quarters.
>
> The price-earnings ratio is also sometimes known as "price multiple" or "earnings multiple".
>
> In general, a high P/E suggests that investors are expecting higher earnings growth in the future compared to companies with a lower P/E. However, the P/E ratio doesn't tell us the whole story by itself. It's usually more useful to compare the P/E ratios of one company to other companies in the same industry, to the market in general or against the company's own historical P/E. It would not be useful for investors using the P/E ratio as a basis for their investment to compare the P/E of a technology company (high P/E) to a utility company (low P/E) as each industry has much different growth prospects.
>
> The P/E is sometimes referred to as the "multiple", because it shows how much investors are willing to pay per dollar of earnings. If a company were currently trading at a multiple (P/E) of 20, the interpretation is that an investor is willing to pay \$20 for \$1 of current earnings.

It is important to understand a problem that arises with the P/E measure, and to avoid basing a decision on this measure alone. The denominator (earnings) is based on an accounting measure of earnings that is susceptible to forms of manipulation, making the quality of the P/E only as good as the quality of the underlying earnings number. Using (GAAP) reported earnings vs using (non-GAAP) operating earnings is also a common source of confusion.

## P/E for a fund or an index

There are multiple ways to compute the P/E of a fund (or an index) as a composite of individual companies' earnings and market values. The following describes distinct methodologies for TTM (Trailing Twelve Months) P/Es. It is important to only compare P/E values computed with the same methodology. There is no consensus on which approach is better.[^3]

S&P computes the [S&P 500 index](../fundos-e-etfs/s-and-p-500-index.md) TTM P/E by dividing the current index price by the sum of the TTM earnings (positive or negative) of all constituents. To have a more manageable number for the index level, the sum of the earnings is divided by a fixed scale factor called the divisor.[^4] In other words, the P/E of the index is directly proportional to the aggregate market capitalization divided by the aggregate earnings. The State Street SPDR funds display TTM P/E for the indices they track (for example, S&P), based on a weighted harmonic average computation, which is mathematically equivalent to the S&P methodology.

ETF.com follows the same methodology as S&P for all ETFs it tracks.[^5]

MSCI follows the same methodology as S&P for all indices it publishes.[^6] PE information from MSCI is only available to subscribers though.

Vanguard provides a TTM P/E metric on the Web pages describing its funds, using the following methodology.[^7] First, the P/E of each constituent is determined, based on price and TTM earnings. Then a weighted [harmonic average](https://en.wikipedia.org/wiki/Harmonic_mean) of such individual P/Es is computed, associating a weight to each constituent proportional to its market value relative to the aggregate market value of the fund. Using a harmonic average presents the advantage of reducing the effect of outliers (for example, companies with very small earnings, hence a high P/E). Companies with negative earnings were included in the computation until May 2017 (like S&P does). Starting from June 2017, Vanguard aligned its methodology with Morningstar and now excludes companies with negative earnings from the computation.[^8]

Morningstar performs a computation similar to Vanguard, while applying a filter to individual P/Es.[^9] Negative values are eliminated (and corresponding companies not included in the aggregate market value). Then the weighted harmonic average is computed. Note that this TTM P/E metric isn't directly accessible via the Morningstar Web pages, which display a Forward P/E (based on analysts estimates) instead of a Trailing (TTM) P/E.

## Shiller PE10

[Robert Shiller](../../arquivo/biografias/robert-shiller.md) has developed a stock valuation metric known as "PE10"; alternatively called CAPE (Cyclically Adjusted Price Earnings) ratio, or Shiller PE ratio. It is a variation of P/E, but with EPS (Earnings Per Share) averaged over the prior 10 years. Both terms (Price and Earnings) have to be expressed in real terms, i.e. adjusted for inflation.[^10]

``` math
\text{PE10} = \frac{\text{Stock Price}}{\text{average EPS over prior 10 years}}
```

Note that Professor Shiller uses the same methodology as Standard & Poor's (S&P) to compute the 'Price' and 'Earnings' components of the equation (that is, a simple aggregate).

## External links

- [Shiller PE10 nearing nosebleed territory?](https://www.bogleheads.org/forum/viewtopic.php?t=112450)

[^1]: [P/E Ratio](https://www.fidelity.com/learning-center/trading-investing/technical-analysis/technical-indicator-guide/pe-ratio), Fidelity

[^3]: Multiple pros and cons articles are mentioned in [Morningstar and P/E TTM: what a wonderful world!](https://www.bogleheads.org/forum/viewtopic.php?t=199804).

[^4]: [Inside the S&P 500: PE and Earnings Per Share](https://www.indexologyblog.com/2014/02/07/inside-the-sp-500-pe-and-earnings-per-share/), S&P Dow Jones Indices

[^5]: [Why ETF Price/Earnings Ratios Lie](https://www.etf.com/sections/etfcom-analysis/why-etf-priceearnings-ratios-lie), ETF.com

[^6]: [MSCI Methodology for Calculating Fundamental Data Ratios at Index Level, May 2006](https://www.msci.com/eqb/methodology/meth_docs/MSCI_May06_IndexLevelRatiosMethodology.pdf), MSCI

[^7]: Vanguard does not provide a methodology document. The description was obtained in an [exchange with Vanguard support](https://www.bogleheads.org/forum/viewtopic.php?f=10&t=199804&p=3076893#p3076893).

[^8]: [Vanguard changed their way of computing PE ratios](https://www.bogleheads.org/forum/viewtopic.php?p=3504723#p3504723).

[^9]: [Average Price Ratios: Morningstar Methodology Paper](http://corporate.morningstar.com/US/documents/MethodologyDocuments/MethodologyPapers/MorningstarPriceRatioAverages_Methodology.pdf), Morningstar, 2005 (link quebrado)

[^10]: [Online Data - Robert Shiller](http://www.econ.yale.edu/~shiller/data.htm)
