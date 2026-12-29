---
titulo: "World bond / stock portfolio"
fonte: "https://www.bogleheads.org/wiki/World_bond_/_stock_portfolio"
revisado_em: "2026-05-25"
licenca: "CC BY-SA 4.0"
categorias: ["asset allocation", "mutual funds", "portfolios"]
---

# World bond / stock portfolio

The **World bond / stock portfolio** is a portfolio proposed by [William F. Sharpe](../geral/william-f-sharpe-bf3b.md). It consists of global stocks and bonds, held in [free-float](../geral/free-float-methodology-2074.md) market proportions.[^1]

## Components

There is currently no single retail fund that implements a World Bond/Stock (WBS) portfolio in the way described by Sharpe. To address this, he has suggested a four-fund proxy[^2][^3] and also a two-fund proxy[^4] for WBS consisting of established Vanguard index funds.

A four-fund proxy for WBS consists of:

| Component fund  | Asset class  |
|-----------------|--------------|
| VTSAX (or VTI)  | US stocks    |
| VTIAX (or VXUS) | Ex-US stocks |
| VBTLX (or BND)  | USD bonds    |
| VTABX (or BNDX) | Ex-USD bonds |
|                 |              |

A two-fund proxy for WBS consists of:

| Component fund | Asset class   |
|----------------|---------------|
| VT             | Global stocks |
| BNDW           | Global bonds  |
|                |               |

Of course, it is also possible to implement something similar with non-Vanguard funds.

## Allocations

The index funds used by the WBS proxies described above are held in proportion to their free-float market capitalization. That requires calculating the market capitalization of the index that each fund tracks. This is done by taking each index's market capitalization listed in its most recent factsheet, and then projecting that forward by the change in the fund's adjusted closing prices between the factsheet's publishing date and the current date.

$\mathrm{IndexMarketCap}_\mathrm{Current} = \mathrm{IndexMarketCap}_\mathrm{Factsheet} \times \frac{\mathrm{TrackingFundPrice}_\mathrm{Current}}{\mathrm{TrackingFundPrice}_{\mathrm{FactsheetDate}}}$

Note: VBTLX/BND, VTABX/BNDX, and BNDW track Bloomberg indices which do not publish their market capitalization numbers. Sharpe has suggested that FTSE indexes (for example, WorldBIG) could substitute.[^5][^6]

### Example

Here is an example of the allocation calculations as of June 15, 2025:

| Component fund | Asset class   | Tracked index                                  | Index factsheet market cap | Index factsheet date | Adjusted closing price on factsheet date | Latest adjusted closing price (June 15, 2025) | Projected market cap (June 15, 2025)        | Allocation (June 15, 2025)                  |
|----------------|---------------|------------------------------------------------|----------------------------|----------------------|------------------------------------------|-----------------------------------------------|---------------------------------------------|---------------------------------------------|
| VT             | Global stocks | FTSE Global All Cap Index                      | \$90.42T                   | May 30, 2025         | \$123.37                                 | \$124.95                                      | \$91.58T (= \$90.42T × \$124.95 / \$123.37) | 62.43% (= \$91.58T / (\$55.08T + \$91.58T)) |
| BNDW           | Global bonds  | FTSE WorldBIG (substitute for Bloomberg index) | \$54.93T                   | May 31, 2025         | \$68.58                                  | \$68.77                                       | \$55.08T (= \$54.93T × \$68.77 / \$68.58)   | 37.57% (= \$55.08T / (\$55.08T + \$91.58T)) |
|                |               |                                                |                            |                      |                                          |                                               |                                             |                                             |

### Current allocations

Here are the current allocations for the four-fund proxy, updated in real time:

|                                                                                                                                                |
|------------------------------------------------------------------------------------------------------------------------------------------------|
| *(Tabela ou planilha incorporada: nao veio na exportacao, ver a fonte.)*                                                                       |
| Source: [GMP: Global Market Portfolio](https://docs.google.com/spreadsheets/d/1VFfGgf-oscxsnyjHLsdIGNa5WfxI00XG_51xxr5VUn4/edit#gid=717958008) |

Here are the current allocations for the two-fund proxy, updated in real time:

|                                                                                                                                                |
|------------------------------------------------------------------------------------------------------------------------------------------------|
| *(Tabela ou planilha incorporada: nao veio na exportacao, ver a fonte.)*                                                                       |
| Source: [GMP: Global Market Portfolio](https://docs.google.com/spreadsheets/d/1VFfGgf-oscxsnyjHLsdIGNa5WfxI00XG_51xxr5VUn4/edit#gid=717958008) |

Note: The total allocation to VTI and VXUS in the four-fund proxy might not precisely equal the VT allocation in the two-fund proxy. This is because VTI tracks a [CRSP](https://www.bogleheads.org/wiki/CRSP_equity_indexes) index which differs slightly from the [FTSE](../geral/ftse-group-4e9a.md) index that VT tracks.

## Rebalancing

*Ver tambem: [Rebalancing](../geral/rebalancing-43c9.md)*

The World Bond/Stock (WBS) portfolio holds each individual asset (that is, individual stock or bond) in proportion to its free-float market capitalization. Equivalently, it holds the same fraction of each asset’s free-float shares outstanding. That is, **(shares held) / (free-float shares outstanding)** is the same for every individual asset.

Framing WBS this way shows that rebalancing is needed only when an asset’s free-float supply changes the fraction of shares held (for example, new issuances, buybacks, or redemptions).

Conversely, events like price changes and dividend payments do *not* require rebalancing since they leave the fraction of shares held unchanged. As a result, WBS requires less frequent rebalancing than traditional fixed-weight portfolios (for example, a 60/40 stock/bond mix), which must rebalance whenever asset prices change.

If WBS assets are held through a *single* index fund, the fund handles rebalancing internally. But if assets are split across *multiple funds* (for example, stocks in VT and bonds in BNDW), their underlying free-float supply may change at different rates. This causes the share fractions held by the different funds to drift apart, requiring occasional manual rebalancing between the funds to realign them.

## Adjusting for personal circumstances

The World Bond/Stock portfolio mirrors the holdings of the average publicly invested portfolio, thereby taking on average investment risk and producing average return.[^7] This makes it a good default strategy.

Nevertheless, Sharpe notes that someone may justifiably deviate from this strategy to adjust for personal circumstances.[^8] Adjustments discussed by Sharpe include:

- **Adding a riskless asset.** For example, using certain inflation-adjusted investments (like [TIPS](../geral/treasury-inflation-protected-security-8a7f.md)) to cover a portion of real expenses.[^9]
- **Tilting asset allocations.** For example, adjusting the stock/bond ratio to account for factors like [human capital](../geral/human-capital-a7c8.md).[^10]

### Tilting using adaptive asset allocation

Sharpe proposes Adaptive Asset Allocation Policies, which allow asset class tilting while still remaining anchored to the dynamics of the WBS portfolio.[^11] This enables customization while continuously adapting to changes in the relative risk between asset classes.

It works as follows. Start with a desired initial allocation. Then update each asset class weight using:

$\mathrm{UpdatedWeight} = 
\mathrm{CurrentMarketWeight} \times
\frac{\mathrm{InitialDesiredWeight}}{\mathrm{InitialMarketWeight}}$

Finally, normalize the updated weights to get the new allocation. For example:

| Component fund | Asset class   | Initial desired weight | Initial market weight | Current market weight | Updated weight         | Normalized allocation              |
|----------------|---------------|------------------------|-----------------------|-----------------------|------------------------|------------------------------------|
| VT             | Global stocks | 80%                    | 60%                   | 55%                   | 73.33% (= 55% × 80/60) | 76.52% (= 73.33 / (73.33 + 22.50)) |
| BNDW           | Global bonds  | 20%                    | 40%                   | 45%                   | 22.50% (=45% × 20/40)  | 23.48% (= 22.50 / (73.33 + 22.50)) |
|                |               |                        |                       |                       |                        |                                    |

## References

## External links

- [Retirement Income Analysis With Scenario Matrices (RISMAT)](https://web.stanford.edu/~wfsharpe/RISMAT/), William F. Sharpe, viewed August 20, 2017.
  - [Chapter 7. The Market Portfolio](https://web.stanford.edu/~wfsharpe/RISMAT/RISMAT-7.pdf)
- "[In Pursuit of the Perfect Portfolio: William F. Sharpe](https://youtu.be/XsXOLZ9U7jI?t=2344)." *[YouTube](http://youtube.com)*, uploaded by [MIT Laboratory for Financial Engineering](https://www.youtube.com/@mitlaboratoryforfinanciale6144), 26 May, 2016.
- [Adaptive Asset Allocation Policies](https://web.stanford.edu/~wfsharpe/aaap/wfsaaap.pdf), William F. Sharpe, November 2009.
- [Bill Sharpe's preferred portfolio](https://www.bogleheads.org/forum/viewtopic.php?t=207804)
- [Meet the Global Market Portfolio](https://www.forbes.com/sites/phildemuth/2014/07/30/meet-the-global-market-portfolio-the-optimal-portfolio-for-the-average-investor/#21da5d7370d1), Phil DeMuth, July 30, 2014. Forbes.
- [Proposed overhaul of World Bond/Stock Portfolio wiki page](https://www.bogleheads.org/forum/viewtopic.php?t=456731)

[^1]: William F. Sharpe, [Retirement Income Scenario Matrices 7. The Market Portfolio](https://web.stanford.edu/~wfsharpe/RISMAT/RISMAT-7.pdf), Stanford University (Creative Commons)

[^2]:

[^3]: William F. Sharpe, [The Four-fund Proxy for the World Bond Stock Fund](https://retirementincomeanalysis.blogspot.com/2019/08/the-four-fund-proxy-for-wold-bond-stock.html), August 2019

[^4]: William F. Sharpe, [A Two-fund Proxy for the World Bond Stock Fund](https://retirementincomeanalysis.blogspot.com/2019/09/a-two-fund-proxy-for-world-bond-stock.html), September 2019

[^5]:

[^6]:

[^7]: William F. Sharpe, [The Arithmetic of Active Management](https://web.stanford.edu/~wfsharpe/art/active/active.htm), Association for Investment Management and Research, February 1991

[^8]: Charles Rotblut, William F. Sharpe, [Allocate by Market Weight (And Adjust for Personal Circumstances)](https://www.aaii.com/files/PDF/9314_allocate-by-market-weight-and-adjust-for-personal-circumstances.pdf), American Association of Individual Investors

[^9]: William F. Sharpe, [Retirement Income Analysis with scenario matrices, Chapter 6. Inflation-Protected Investments](https://web.stanford.edu/~wfsharpe/RISMAT/RISMAT-6.pdf), Stanford University (Creative Commons)

[^10]:

[^11]: William F. Sharpe, [Adaptive Asset Allocation Policies](https://web.stanford.edu/~wfsharpe/aaap/wfsaaap.pdf), Stanford University
