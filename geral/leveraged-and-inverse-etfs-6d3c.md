---
titulo: "Leveraged and inverse ETFs"
fonte: "https://www.bogleheads.org/wiki/Leveraged_and_inverse_ETFs"
revisado_em: "2026-11-26"
licenca: "CC BY-SA 4.0"
categorias: ["etfs"]
---

# Leveraged and inverse ETFs

**Leveraged and inverse ETFs** ([Exchange-traded funds](https://www.bogleheads.org/wiki/Exchange-traded_funds))[^1] are ETF structures intended to provide returns that are positive or negative multiples of an equivalent ETF benchmark. The purpose of this article is to explain why these ETFs present significant risks as long-term investments.

**Aviso (warning):** The SEC and FINRA has issued a joint alert, "Leveraged and Inverse ETFs: Specialized Products with Extra Risks for Buy-and-Hold Investors." It states:[^2]

> The SEC staff and FINRA are issuing this Alert because we believe individual investors may be confused about the performance objectives of leveraged and inverse exchange-traded funds (ETFs). Leveraged and inverse ETFs typically are designed to achieve their stated performance objectives on a daily basis. Some investors might invest in these ETFs with the expectation that the ETFs may meet their stated daily performance objectives over the long term as well. \[...\] Only invest if you are confident the product can help you meet your investment objectives and you are knowledgeable and comfortable with the risks associated with these specialized ETFs.

## Overview

There are 3 structures:[^3]

- **Leveraged ETFs** seek to deliver multiples of the performance of the index or benchmark they track.
- **Inverse ETFs** (also called "short" funds) seek to deliver the *opposite* of the performance of the index or benchmark they track.
- **Leveraged inverse ETFs** (also known as "ultra short" funds) seek to achieve a return that is a multiple of the inverse performance of the underlying index.

Here are several example ETF descriptions:

- **ProShares UltraPro S&P500 (UPRO)** seeks daily investment results, before fees and expenses, that correspond to three times (3x) the daily performance of the S&P 500^(®).[^4]
- **ProShares Ultra S&P500 (SSO)** seeks daily investment results, before fees and expenses, that correspond to two times (2x) the daily performance of the S&P 500^(®).[^5]
- **ProShares UltraShort S&P500 (SDS)** seeks daily investment results, before fees and expenses, that correspond to two times the inverse (-2x) of the daily performance of the S&P 500^(®).[^6]
- **Direxion Emerging Markets Bear 3X ETF (EDZ)** seeks daily investment results, before fees and expenses, of 300% of the inverse (or opposite) of the performance of the MSCI Emerging Markets Index.[^7]

Let's look at the 4th example fund provider, Direxion. Notice that Direxion itself[^8] says these funds are for "short-term trading." This is not a detail or a pro forma disclaimer - it is explicitly displayed in the figure below.

|     |
|-----|
|     |

**Direxion fund categories**

The first category, "Long Term Investment" contains 3 ETFs which match a benchmark. The second category contains 2 leveraged ETFs ("3X") and is titled "Short Term Trading" which is a warning sign that these ETFs will perform differently than those intended for long-term investments. The link "Are Direxion Shares ETFs for you?" is an additional warning sign, as there would be no reason to ask this question if these ETFs performed similarly to ETFs intended for long-term investments.

Brokerages typically require customers to sign a special disclaimer to open a margin account. Everyone understands that using leverage in the form of a margin account is taking on a big risk, the risk of losing more than your total investment. It is a mistake to think you can get essentially similar results, more conveniently and without the risk of losing more than your investment, simply by using an inverse or leveraged ETF.

Anyone thinking of using an inverse or leveraged ETF needs to read and understand the fund company's factsheets and prospectus, which disclose the issues in language varying from veiled to clear.

## How does a daily leveraged ETF work?

A daily leveraged ETF holds a combination of derivatives and actual securities to track a multiple of the underlying index's daily performance.

Let's examine ProShares UltraPro S&P500 (UPRO), which promises to deliver 3x the daily performance of the S&P 500. It does this by holding 77% individual S&P 500 stocks, nominal exposure to 215% of the S&P 500 through total return swaps, and 8% S&P futures. Add it all up, and you get exposure to 300% of the S&P 500’s daily performance.[^9]

Total return swaps are contracts between the ETF and major investment banks. For UPRO, every day the banks pay the ETF the value of the S&P 500’s total return for that day, and in return the ETF pays the banks a pre-negotiated rate of interest, which is close to the short term treasury rate. As of May 2019, the borrowing rate of some UPRO's swap agreements was 3.01%.[^10] The corresponding cost is NOT included in UPRO's 0.92% expense ratio.

## Daily results are significantly different than long-term

It is critical to understand that a movement in one direction followed by an equal movement in the opposite direction will **not** get you back to the starting value. For example, a gain of 10% followed by a loss of 10% will end up with a loss of 1.0%.[^11] This is nothing but math at work. The math works the same for any investment – regardless if it’s a single stock or a fund. See [Percentage gain and loss](../geral/percentage-gain-and-loss-754e.md) for the details.

This math will be very evident as a fund performs over time. If the market has equal gains and losses over a period, the fund’s value will always be lower. For example, 6 consecutive days which alternate as +10% then -10% will result in a loss of 3.0%.[^12] The change in loss from 1.0% to 3.0% is known as *volatility decay*.[^13]

Over the course of a single day, the fund will generate a return as advertised. For example, a 3X leveraged fund will generate three times the gain (and loss) of an unleveraged fund.

However, that’s not the entire story. Leveraged funds [rebalance](https://www.bogleheads.org/wiki/rebalance) their exposure to their underlying benchmarks on a daily basis by trimming or adding to their positions. Over time, a longer-term investor is unlikely to continue to receive the fund's multiple of the benchmark's returns.[^14]

Investment returns compound over time. The effects of compounding will also cause the fund to deviate from the fund's stated objective, e.g. 2X or 3X of the index's return. In trending periods, compounding can enhance returns, but in volatile periods, compounding may hurt returns. Generally speaking, the greater the multiple or more volatile a fund's benchmark, the more pronounced the effects can be.[^15]

It is why the fund’s fact sheets have disclaimers stating that performance is only guaranteed on a daily basis.

## A comprehensive example

Now, let's illustrate how big the difference is between "daily" and long-term results.

Some investors think they see interesting theoretical possibilities for using [leverage](../geral/leverage-b5cb.md) in long-term investing. If so, they should **not** think that over long periods of time they can get double the return of the S&P 500 simply by investing in a 2X leveraged S&P 500 ETF.

The word "daily" has a very precise meaning. These products double or triple the long or short index for a single day, so **if you are someone who trades in and out of positions on a daily basis**, they actually do pretty much what you'd expect. Not so over long periods, **and the difference can be large**.

The ETF companies disclose this point fairly clearly in the factsheets, such as:

> **Direxion:** "This leveraged ETF seeks a return that is -300% the return of its benchmark index for a single day. The fund should not be expected to provide three times the return of the benchmark’s cumulative return for periods greater than a day.", and  
>   
> **ProShares:** "Due to the compounding of daily returns, ProShares' returns over periods other than one day will likely **differ in amount** and possibly **\[differ in\] direction** from the target return for the same period."

To illustrate the potential impact, let's ask: "**How much is that in dollars?**" which is quantified in the following sections.

### "differ in amount"

"Differ in amount" means that the "2X" fund might not deliver twice the return of the index. For example, ProShares Ultra S&P 500 ETF, SSO began in 6/2007. \$10,000 invested in the Vanguard 500 Index fund would have gained a total of \$6,966 in total return since that time (6/20/2006 to 12/31/2013). Did the Ultra fund earn twice that (\$13,932)?

|     |
|-----|
|     |

**Comparison of ProShares Ultra S&P 500 (SSO) to Vanguard 500 Index (VFINX)**

It did not. It earned \$6,097, which is less than the Vanguard 500 Index fund earnings. *The 2X ETF earned less than the straight, unleveraged, direct investment.*

### "Differ in direction"

This is a way of saying that over periods of more than a day, your ETF could go down even when the inverse or leveraged index it is tied to goes up. This is why ProShares says "Investors should monitor their holdings consistent with their strategies, as frequently as daily."

We will illustrate with a deliberately-picked and unusual period (December 31, 2007 to December 31, 2010), but it is a valid illustration of the effect of volatility decay on a leveraged ETF. Before showing the results, here is a question.

Over this time period, an investment of \$10,000 in Vanguard 500 Index fund lost \$846. Knowing this, which of these three investments do you think did the best over that time period?

  
a\) Vanguard 500 Index Fund (VFINX)

b\) ProShares Ultra S&P (SSO), "two times (2x) the daily performance of the S&P 500"

c\) ProShares UltraShort S&P (SDS), "two times the inverse (-2x) of the daily performance of the S&P 500."

**The answer is (a)**. If you reasoned that since the S&P 500 lost money, an ETF that shorts the S&P ought to have made money, you were mistaken.

- The Vanguard 500 index fund lost \$846.
- ProShares Ultra S&P (SSO), the 2X ETF for the same index lost. But it didn't lose just twice as much as VFINX, it lost over four times as much-- \$4,050.
- ProShares UltraShort S&P (SDS), the 2X short ETF (-2X, gains if benchmark drops) which should have earned a profit, lost even more -- \$4,595.

Over this time period, you could have been right about the *direction* of the S&P but still lost money. And this isn't just a matter of a few percent or an expense ratio difference, *the loss is more than 4.8 times the amount of an unleveraged direct investment*.[^16]

|     |
|-----|
|     |

**Comparison of ProShares Ultra S&P (SSO), ProShares Ultra S&P 500 (SDS) and Vanguard 500 Index (VFINX)**

## Historical drawdowns

A major risk presented by leveraged funds is how the impact of stock market crises can get magnified. Drawdowns (sudden loss of value) will get amplified in both depth and duration. The following chart (1955-2019) presents a simulation of a regular index fund, a 2x leverage fund and a 3x leverage, all tracking the S&P 500 index. As you can see, the oil crisis in the 70s would have been magnified with dizzying drops and drawdowns lasting more than a decade. The more recent Internet and financial crises would have led to nearly two decades of misery, finally followed by a steep recovery. Staying the course with a long term investment in leveraged funds during such a crisis would seem extremely challenging.[^17]

||
||
||

## Risks and rewards

As clearly illustrated by the charts in previous sections, leveraged (and inverse) ETFs are much more volatile than corresponding indices (and index funds). Between Jan-10 and Dec-19, the standard deviation of monthly returns was amplified by approximately the amount of leverage:[^18]

- VFIAX (regular S&P 500 passive index fund from Vanguard): 12.5%
- SSO (ProShares Ultra S&P500, 2x leverage): 25.3%
- UPRO (ProShares UltraPro S&P500, 3x leverage): 38.4%

A historical simulation of leveraged funds over the 1955 to 2019 time period showed similar characteristics:[^19]

- Regular S&P 500 passive fund: 14.4%
- S&P 500 2x leverage: 29.0%
- S&P 500 3x leverage: 43.6%

The question becomes the following. If a steely investor had been able to cope with such increased volatility (including dizzying drawdowns), what would have been the rewards for staying the course? Real-life funds would have provided attractive annualized growth from 2010 to 2019 (VFIAX 13.5%, SSO 23.6%, UPRO 32.8%), but this isn't a terribly representative time period, since it was essentially a long bull market.

Using the historical simulation, we can study rolling (annualized) returns over a much longer time frame, including three major crises of the US stock market.[^20]

||
||
||

As the table indicates, over short periods of time, leveraging can deliver stronger returns, albeit with a lot of risk. Over longer periods, the return premium disappears on average while the risk (dispersion of outcomes) remains very acute. Overall, the case for rewards (i.e. improved annualized returns) seems remarkably weak for long-term buy and hold investments, compared to the volatility and drawdown risks previously quantified.

## Summary

Regardless of what you might or might not think about the possible usefulness of a long-term [leveraged](../geral/leverage-b5cb.md) position achieved by using margin, leveraged and inverse ETFs are completely different products and do not give remotely comparable results.

In short, leveraged and inverse ETFs are specialized products, which present major risks as long-term buy and hold investments and little rewards in return for such risks. It is not advisable to use these products as part of a regular asset allocation.

## Other points of view

Long-term risks associated with a specific asset can sometimes be mitigated by using another asset (for example, using rebalancing and risk parity strategies[^21]). These are sophisticated portfolios, constructed by investors who fully understand all the risks described above; they accept the irreducible potential risk of any portfolio, no matter how carefully constructed, that contains high-risk assets.

An article in the *Journal of Indexes,* authored by Joanne Hill and George Foster, both of ProShares, note that "it is likely that leveraged and inverse ETFs are commonly being utilized as short-term tactical trading tools" but state that, nevertheless, by applying certain rebalancing strategies, "leveraged and inverse funds have been and can be used successfully for periods longer than one day." The article, "Understanding Returns of Leveraged and Inverse Funds",[^22] gives a detailed analysis of how volatility affects leveraged and inverse ETFs.

Another article authored by Cliff Asness, from AQR Capital Management, "Risk Parity: Why We Lever",[^23] advocates that "willingness to use modest leverage allows a risk parity investor to build a more diversified, more balanced, higher-return-for-the-risk-taken portfolio."

## Notes

## See also

- [Exchange-traded funds](https://www.bogleheads.org/wiki/Exchange-traded_funds)
- [Leverage](../geral/leverage-b5cb.md)

## References

## External links

- [Considerations for Geared Investing](http://www.proshares.com/considerations_geared_investing.html), by [ProShares](http://www.proshares.com/about/index.html). A brief overview of Geared ETFs.
- [What You Should Know about Geared Fund Performance](http://www.proshares.com/media/documents/geared_fund_performance.pdf), by [ProShares](http://www.proshares.com/about/index.html). A guide that covers several key concepts about geared fund performance.
- [\[Wiki article update - Inverse and leveraged ETFs\]](https://www.bogleheads.org/forum/viewtopic.php?t=296428)
- [Leveraged Funds – Historical Modeling](https://www.bogleheads.org/blog/2022/12/25/leveraged-funds-historical-modeling/), Bogleheads blog post by forum member siamond. A technical deep-dive intended for investing researchers who understand the concept of leveraged funds and the risks involved. December 25, 2022. Discussed in this [Re: Simulating Returns of Leveraged ETFs](https://www.bogleheads.org/forum/viewtopic.php?p=7025414)

[^1]: *Leveraging* is also called *gearing*. *Leveraged* ETFs and *Geared* ETFs mean the same thing.

[^2]: [Leveraged and Inverse ETFs: Specialized Products with Extra Risks for Buy-and-Hold Investors](http://www.finra.org/investors/alerts/leveraged-and-inverse-etfs-specialized-products-extra-risks-buy-and-hold-investors), Financial Industry Regulator Authority, August 18, 2009

[^3]:

[^4]: [ProShares ETFs: UltraPro S&P500](http://www.proshares.com/funds/upro.html)

[^5]: [ProShares ETFs: Ultra S&P500](http://www.proshares.com/funds/sso.html)

[^6]: [ProShares ETFs: UltraShort S&P500](http://www.proshares.com/funds/sds.html)

[^7]: [Direxion Daily Emerging Markets Bear 3x Shares](http://www.direxionfunds.com/products/direxion-daily-emerging-markets-bear-3x-etf)

[^8]: [Leveraged ETF List \| Direxion](http://www.direxionfunds.com/signs)

[^9]: [ProShares Geared Funds Annual](https://www.proshares.com/resources/prospectus_reports.html) 5/31/2019, market exposure on printed page LIX.

[^10]: [ProShares Geared Funds Annual](https://www.proshares.com/resources/prospectus_reports.html) 5/31/2019, swap agreements on printed page 138, e.g. BNP Paribas rate as of May 31, 2019.

[^11]: Details are in this [Re: \[Wiki article update - Inverse and leveraged ETFs\]](https://www.bogleheads.org/forum/viewtopic.php?p=4882043)

[^12]:

[^13]: Also known as [volatility drag](https://www.bogleheads.org/wiki/volatility_drag), but *volatility decay* is the term used for leveraged funds.

[^14]: [Effects Of Daily Rebalancing and Compounding on Geared Investing](https://www.proshares.com/funds/performance/the_universal_effects_of_compounding.html), ProShares

[^15]:

[^16]: The loss is 4.8 times = 4050/846 for the 2X ETF, 5.4 times = 4,595/846 for the short -2X ETF.

[^17]: [Bogleheads blog (2019): Leveraging S&P 500 – Quantitative Analysis](https://finpage.blog/2019/12/12/leveraging-sp-500-quantitative-analysis/)

[^18]:

[^19]:

[^20]:

[^21]: Investopedia: [Risk Parity](https://www.investopedia.com/terms/r/risk-parity.asp)

[^22]: Joanne Hill and George Foster (2009), [Understanding Returns of Leveraged and Inverse Funds](http://www.indexuniverse.com/publications/journalofindexes/joi-articles/6414-understanding-returns-of-leveraged-and-inverse-funds.html?showall=&fullart=1&start=7). Joanne Hill is Head of Investment Strategy at ProShares; George Foster is Chief Investment Officer.

[^23]: Click Asness (2014), [Risk Parity: Why We Lever](https://www.aqr.com/Insights/Perspectives/Risk-Parity-Why-We-Fight-Lever).
