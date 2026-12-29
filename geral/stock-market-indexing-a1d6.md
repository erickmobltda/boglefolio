---
titulo: "Stock market indexing"
fonte: "https://www.bogleheads.org/wiki/Stock_market_indexing"
revisado_em: "2026-05-12"
licenca: "CC BY-SA 4.0"
categorias: ["indexing"]
---

# Stock market indexing

The growing popularity of index-based investing through [mutual funds](../geral/mutual-fund-49ea.md) and [exchange-traded funds](../geral/exchange-traded-fund-475b.md) (ETFs) has led to a large increase in index providers. Many of these providers license their indexes to investment companies and receive royalty payments in return.[^1]

For investors, this growth has created more index fund choices. However, because index providers measure and divide the stock market in different ways, the returns of these funds can vary significantly over the short- and medium-term.[^2]

## Benchmark indexes

The benchmark indexes created by the major index providers share a number of characteristics.

### Benchmark index strategy box

These characteristics place benchmark indexes in the *Passive* security selection and *Capitalization* security weighting segment of the Index Strategy Box (see Figure 1). The index weighting of securities is based on the [market capitalization](../geral/market-capitalization-3494.md) of the companies included in the index.

|     |
|-----|
|     |

Figure 1. Index strategy box[^3]

### Benchmark index style box

In general, the stock market breaks down into three levels of [market capitalization](../geral/market-capitalization-3494.md) and three [styles](../geral/stock-basics-a237.md), resulting in a 3 × 3 "style" box showing large cap, mid cap and small cap stocks, divided among value, blend, and growth stocks:

|           |       |       |        |
|-----------|-------|-------|--------|
|           | Value | Blend | Growth |
| Large cap | LV    | LB    | LG     |
| Mid cap   | MV    | MB    | MG     |
| Small cap | SV    | SB    | SG     |

Table 1. Total Market Index style box (%)

You may also see an expanded breakdown of market cap ranges that includes Mega cap, Micro cap, and Nano cap stocks.

| Size characterization       | Capitalization range                   |
|-----------------------------|----------------------------------------|
| Mega capitalization stocks  | Over \$200 billion                     |
| Large capitalization stocks | Between \$10 billion and \$200 billion |
| Mid capitalization stocks   | Between \$2 billion and \$10 billion   |
| Small capitalization stocks | Between \$300 million and \$2 billion  |
| Micro capitalization stocks | Between \$30 million and \$375 million |
| Nano capitalization stocks  | Below \$50 million                     |

Table 2. Market capitalization

In addition to index provider companies, since 1960 the Center for Research in Security Prices [CRSP](https://www.bogleheads.org/wiki/CRSP_equity_indexes)[^4] has provided the academic community with market return data extending from 1926 to the present. CRSP offers Historical Cap-Based Portfolio data tracking micro, small, mid and large-cap stock. For the cap-based portfolios, CRSP ranks all NYSE companies by market capitalization and then divides them into ten equally populated portfolios. Amex and NASDAQ stocks are then placed into the deciles determined by the NYSE breakpoints, based on their market capitalization. CRSP portfolios 1-2 represent large cap stocks, portfolios 3-5 represent mid-caps, portfolios 6-8 represent small caps, and portfolios 9-10 represent a benchmark of micro-cap stocks.[^5]

Starting in 2010, CRSP also provides its own investable capitalization-based indexes, which are now tracked by index funds like Vanguard, and defined in a different way from the historical cap-based portfolios (see [Index methodology](#Index_methodology "wikilink") below).

## Index providers

One way that index providers can segment the equity market is by the [market capitalization](../geral/market-capitalization-3494.md) of the companies in the index. This figure shows breakpoints for the Russell family of US equity indexes. Investors following the [Bogleheads investment philosophy](https://www.bogleheads.org/wiki/Bogleheads_investment_philosophy) typically choose a fund that tracks a broad US equity index. For Russell, that would be the Russell 3000 Index.

The table below lists the top index providers, the provider's broad market index, and the top fund that tracks that index.

| Index provider                                                                                                               | Broad market index                                                                                                                            | Largest fund tracking index                                                                                                          | Total Assets[^6] (billions) |
|------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------|-----------------------------|
| [CRSP](https://www.crsp.org/indexes/breakpoints-chart/)                                                                      | [CRSP US Total Market Index](https://www.marketwatch.com/investing/index/crsptm?countrycode=xx)                                               | [Vanguard Total Stock Market](https://investor.vanguard.com/investment-products/etfs/profile/vti)                                    | \$2,100                     |
| Dow Jones                                                                                                                    | [Down Jones U.S. Total Stock Market Index](https://www.marketwatch.com/investing/index/dwcf)                                                  | [Fidelity Total Market Index Fund](https://fundresearch.fidelity.com/mutual-funds/summary/315911693)                                 | \$122                       |
| [MCSI](https://www.msci.com/indexes/group/usa-equity-indexes)                                                                | [MCSI USA IMI Index](https://www.msci.com/indexes/index/664187)                                                                               | None                                                                                                                                 | \-                          |
| [Morningstar](https://advisor.morningstar.com/Principia/pdf/MorningstarIndex_FactSheet.pdf)                                  | [Morningstar US Index](https://indexes.morningstar.com/indexes/details/morningstar-us-market-fsusa00kgp?currency=USD&variant=TR&tab=overview) | None                                                                                                                                 | \-                          |
| [Russell](https://www.lseg.com/content/dam/ftse-russell/en_us/documents/brochures/russell-us-indexes-product-highlights.pdf) | [Russell 3000 Index](https://www.marketwatch.com/investing/index/rua)                                                                         | [iShares Russell 3000 ETF](https://www.ishares.com/us/products/239714/ishares-russell-3000-etf)                                      | \$18                        |
| [S&P](https://www.spglobal.com/spdji/en/landing/investment-themes/us-core/)                                                  | [S&P Total Market Index](https://www.marketwatch.com/investing/index/sptmi?countryCode=xx)                                                    | [iShares Core S&P Total U.S. Stock Market ETF](https://www.ishares.com/us/products/239724/ishares-core-sp-total-us-stock-market-etf) | \$82                        |

Table 3: Index providers and relevant index funds

## Indices and funds

### Index types

Usually, an index provider supplies three different index returns for its market segment:[^7]

- A *Price Index* (Price, PR) which does not include dividends or dividend reinvestment.
- A *Gross Dividend Index* (Total Return, TR) which includes all dividends reinvested.
- A *Net Dividend Index* (Net Return, NR) which recognizes that the dividends are subject to tax and not received by the investor. Only the remaining portion of the dividend (net of tax) can be reinvested.

For benchmarking international indices, the Net Return index is most commonly used. The Morningstar Index Returns[^8] identifies indices by type. (nota: Note the MSCI international index designator of "NR", such as *MSCI EAFE NR USD*. MSCI also supplies indices in local currency (LCL) and US Dollars (USD).[^9])

### US total market

In 1974 by Wilshire Associates established the [Wilshire 5000 Index](https://www.bogleheads.org/wiki/wikipedia%3AWilshire_5000), the first index to measure the entirety of the US public market. In 1984, Russell introduced the [Russell 3000 Index](https://www.bogleheads.org/wiki/wikipedia%3ARussell_Indexes), measuring 98% of the US Market. S&P created its first broad based index of the US market in 1994 with the S&P Composite 1500 index, composed of the S&P 500, S&P 400, and S&P 600 indices. The index measures approximately 85% of the market. The first retail index fund based on a total market index became available in 1992.

| Index provider | Inception | Backdate data | Market coverage |
|----------------|-----------|---------------|-----------------|
| Wilshire       | 1974      | 1971          | 100%            |
| Russell        | 1984      | 1984          | 98%             |
| Dow Jones      | 1991      | 1987          | 100%            |
| Morningstar    | 1998      | 1998          | 97%             |
| MSCI           | 2004      | 2004          | 99.5%           |
| S&P            | 2006      | 2006 (?)      | 100%            |
| CRSP           | 2001      | 2002          | 100% (?)        |

Index inception dates and market coverage

After 2000, the number of index providers in the US market expanded, and indexes broadened to encompass the total market. Russell added 1000 micro cap stocks to its Russell 3000 index to create its broadest index, the Russell 3000e (extended), encompassing 99% of the US market. In 2006, S&P created its S&P Completion Index, which in combination with the S&P 500 index produced the S&P Total Market Index. Between 2000 and 2010, MSCI, Dow Jones, and Morningstar also created broad based total market indexes. (See Figure 1. for a chart of index provider market coverage.)

At present, only Russell provides total market style indexes (Russell 3000 Value and Russell 3000 Growth).

Broad total market indexes from all providers means very low stock turnover[^10] and very similar results across providers, especially over long holding periods.[^11] The differences in return are most often attributed to the breadth of micro cap stocks in a total market index. For example, Morningstar (97%), Russell (98%), and MSCI (99.5%) total market indexes hold lower ranges of micro cap market coverage than does the Wilshire 5000 index (99.9%).

### US large and mid cap

#### Size indices

| Index provider | Inception | Backdate data | Market coverage | Holdings |
|----------------|-----------|---------------|-----------------|----------|
| S&P            | 1954      | 1926          | 75%             | 1-500    |
| Russell        | 1984      | 1984          | 92%             | 1-1000   |
| MSCI           | 1996      | 1992          | 86%             | 1-750    |
| Morningstar    | 1998      | 1998          | 70%             | (?)      |
| Dow Jones      | 2005      | 1991          | 86%             | 1-750    |
| CRSP           | 2001      | 2002          | 85%             | (?)      |

Large Cap Index inception dates and market coverage

| Index provider | Inception | Backdate data | Market coverage | Holdings |
|----------------|-----------|---------------|-----------------|----------|
| Russell        | 1984      | 1984          | 27%             | 200-1000 |
| S&P            | 1991      | 1991          | 7%              | 501-900  |
| MSCI           | 1996      | 1992          | 15%             | 301-750  |
| Morningstar    | 1998      | 1998          | 20%             | (?)      |
| Dow Jones      | 2005      | 1991          | (?)             | 501-1000 |
| CRSP           | 2001      | 2002          | 15%             | (?)      |

Mid Cap Index inception dates and market coverage

### US small cap

*Ver tambem: [Small caps](../geral/small-caps-27fa.md)*

Russell introduced the first small cap index (the Russell 2000) in 1984. Other index providers created small cap indexes in the last decade of the twentieth century: S&P in 1992; MSCI in 1996; Morningstar 1998. The first retail small cap index fund, based on the Russell 2000 index, was initiated in 1989. More institutional investors' small cap allocation assets are benchmarked to the Russell 2000 index than to any other provider.[^12]

#### Size indices

| Index provider | Inception | Backdate data | Market coverage | Holdings    |
|----------------|-----------|---------------|-----------------|-------------|
| Russell        | 1984      | 1984          | 8%              | 1,001-3,000 |
| S&P            | 1994      | 1994          | 3%              | 901-1,500   |
| MSCI           | 1996      | 1992          | 12%             | 751-2,500   |
| Morningstar    | 1998      | 1998          | 7%              | (?)         |
| Dow Jones      | 2005      | 1991          | 12%             | 751-2,500   |
| CRSP           | 2001      | 2002          | 13%             | (?)         |

Small Cap Index inception dates and market coverage

### International and global

*Ver tambem: [Domestic/international](../geral/domestic-international-a439.md)*

| Index Provider | Large Cap      | Mid Cap                                  | Small Cap           |
|----------------|----------------|------------------------------------------|---------------------|
| Dow Jones      | Top 85%        | Top 80% - 90% (overlaps large and small) | 85% - 100%          |
| FTSE           | \> 72%         | between 72% and 92%                      | \< 92%              |
| MSCI           | Top 70% +/- 5% | between 70% and 85% +/- 5%               | between 85% and 99% |
| S&P            | Top 70%        | Top 70% - 85%                            | 85% - 100%          |
|                |                |                                          |                     |

International index market coverage[^13]

## Index methodology

Index providers differ in the ways they select and weight securities in the benchmarks’ return calculation. There are three key issues:[^14]

1.  Security selection and weighting
2.  Calculation of returns
3.  Ongoing index maintenance

To make their indexes more easily investable for index funds, index providers have adopted [free-float](https://www.investopedia.com/terms/f/float.asp) weighting, and added buffer zones to their methodologies. Free float weighting eliminates non-trading shares in a company's capital base. These can include cross-ownership of shares by other companies, government owned shares, privately held shares, and other restricted shares. A company's free-float weighting will reflect the actual amount of shares available for public investment.

All equity-index providers periodically adjust membership to reflect market changes as well as those made necessary by corporate actions such as mergers or spin-offs.[^15] Buffer zones reduce the amount of turnover incurred as stocks migrate across market capitalization and style boundaries. Lower turnover helps reduce transaction costs for funds tracking an index.

Each major index provider has a different methodology for determining buffer zones. For example:

- CRSP: [CRSP U.S. Equity Indexes Methodology Guide](http://www.crsp.chicagobooth.edu/indexes-pages/methodology) (link quebrado)
- Dow Jones: [Dow Jones Size Segment and Style Indexes Methodology](http://www.djindexes.com/mdsidx/downloads/meth_info/Dow_Jones_US_Total_Stock_Market_Indexes_Size-Segment_and_Style_Indexes_Methodology.pdf) (link quebrado)
- FTSE: [FTSE UK Index Series, Ground rules](https://www.ftse.com/products/downloads/FTSE_UK_Index_Series.pdf?836)
- MSCI: [MSCI US Equity Indices Methodology (Nov 11)](https://www.msci.com/eqb/methodology/meth_docs/MSCI_Nov11_USMethod.pdf)
- Russell: [Russell US Indexes Construction and Methodology](https://www.ftse.com/products/downloads/Russell-US-indexes.pdf?272)
- Wilshire: [Wilshire U.S. Style Indexes: A Methodology Overview](https://www.wilshire.com/indexinfo/pdf/Wilshire%20US%20Large-Cap/Wilshire%20US%20Style%20Indexes%20Introduction.pdf) (link quebrado)

The table below shows a summary of methodologies.

[TABLE]

Equity index methodology for major U.S. index providers[^16]

### Alternative methodologies

*Ver tambem: [Alternative indices](../geral/alternative-indices-17b4.md)*

Although most indexes use [market capitalization](../geral/market-capitalization-3494.md) as a basis for fund selection, there are other types of indexes.

## Notes

## See also

- [Alternative indices](../geral/alternative-indices-17b4.md)
- [Bond market indexing](../geral/bond-market-indexing-361a.md)
- [Exchange-traded funds](https://www.bogleheads.org/wiki/Exchange-traded_funds)

## References

## External links

- [What Is an Index? Examples, How It's Used, and How to Invest](https://www.investopedia.com/terms/i/index.asp), from Investopedia

[^1]: Rick Ferri, *All About Index Funds: The Easy Way to Get Started*, Mcgraw-Hill, 2008

[^2]: Craig Israelsen, [Variance Among Indexes](http://www.indexuniverse.com/publications/journalofindexes/joi-articles/2622.html), Index Universe, 2007

[^3]: [Indexing in the 21st Century](http://www.portfoliosolutions.com/f-18.html), Portfolio Solutions Inc.

[^4]: [Center for Research in Security Prices](https://www.refinitiv.com/en/financial-data/pricing-and-market-data/equities-market-data/center-for-research-in-security-prices), Refinitiv

[^5]: [Historical CRSP Cap-Based Portfolios](https://www.crsp.chicagobooth.edu/products/documentation/crsp-cap-based-portfolios), CRSP (link quebrado)

[^6]: As of January 2026

[^7]: [401k Trgt Ret Fund – Pass. to Active Managed, Fee Increase](https://www.bogleheads.org/forum/viewtopic.php?p=749823)

[^8]: [Morningstar Index Returns](http://news.morningstar.com/index/indexReturn.html), Morningstar (link quebrado)

[^9]: [MSCI Equity Indices Overview](http://www.mscibarra.com/products/indices/) (link quebrado)

[^10]: [Portfolio Turnover](https://www.moneychimp.com/articles/index_funds/turnover.htm), moneychimp

[^11]: The data spreadsheet on this page includes data for the Russell 3000 Growth and Russell 3000 Value Indexes

[^12]: [U.S. Equity Indexes Market Share Survey](http://www.russell.com/indexes/about/articles/the_gap_widens.asp) (link quebrado)

[^13]: [Determining the appropriate benchmark: A review of major market indexes](https://www.vanguardcanada.ca/documents/determining-appropriate-benchmark.pdf), Vanguard research

[^14]:

[^15]:

[^16]:
