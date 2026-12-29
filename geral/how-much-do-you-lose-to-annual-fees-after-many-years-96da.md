---
titulo: "How much do you lose to annual fees after many years?"
fonte: "https://www.bogleheads.org/wiki/How_much_do_you_lose_to_annual_fees_after_many_years%3F"
revisado_em: "2026-02-19"
licenca: "CC BY-SA 4.0"
categorias: ["mutual funds"]
---

# How much do you lose to annual fees after many years?

**"How much do you lose to annual fees after many years?**" shows how high [expense ratios](https://www.bogleheads.org/wiki/Expense_ratio) can significantly reduce the amount of money you have in your portfolio. The longer you hold onto funds with high expense ratios, the less money you will have for retirement.

The math works the same way for financial advisors who charge an Asset Under Management (AUM) fee. Whether you have an advisor who charges a 1% AUM fee, or a fund which has a 1% expense ratio, the effect on your portfolio is the same.

## Percentages lost to annual fees

Stated more precisely:

- Assume that you buy an investment and do not touch it for $n$ years. In other words, you do a "lump-sum" investment.
- Assume that the investment has an annual fee $f$, expressed as a percentage. For example, a mutual fund might have an annual fee (an expense ratio) of 1%.
- Assume that the annual fee is taken once per year, at the end of each year. This assumption is a simplification. For example, in reality, a mutual fund calculates its annual fee as a daily fee.
- Temporarily imagine that the annual fee is zero and that your investment grows for $n$ years. The final value of your investment---consider it as "100%."
- What percentage of your investment do you lose to annual fees? The answer is $1 - (1 - f)^{n}$.

Later, we will prove the above formula. First, see the following table and examples.

|           |       |       |       |       |     |       |       |       |       |       |       |       |     |     |     |     |     |      |      |      |      |      |
|-----------|-------|-------|-------|-------|-----|-------|-------|-------|-------|-------|-------|-------|-----|-----|-----|-----|-----|------|------|------|------|------|
|           | 0.05% | 0.10% | 0.15% | 0.20% |     | 0.25% | 0.50% | 0.75% | 1.00% | 1.25% | 1.50% | 1.75% |     | 2%  | 3%  | 4%  | 5%  | 6%   | 7%   | 8%   | 9%   | 10%  |
| 5 years   | 0%    | 0%    | 1%    | 1%    |     | 1%    | 2%    | 4%    | 5%    | 6%    | 7%    | 8%    |     | 10% | 14% | 18% | 23% | 27%  | 30%  | 34%  | 38%  | 41%  |
| 10 years  | 0%    | 1%    | 1%    | 2%    |     | 2%    | 5%    | 7%    | 10%   | 12%   | 14%   | 16%   |     | 18% | 26% | 34% | 40% | 46%  | 52%  | 57%  | 61%  | 65%  |
| 20 years  | 1%    | 2%    | 3%    | 4%    |     | 5%    | 10%   | 14%   | 18%   | 22%   | 26%   | 30%   |     | 33% | 46% | 56% | 64% | 71%  | 77%  | 81%  | 85%  | 88%  |
| 30 years  | 1%    | 3%    | 4%    | 6%    |     | 7%    | 14%   | 20%   | 26%   | 31%   | 36%   | 41%   |     | 45% | 60% | 71% | 79% | 84%  | 89%  | 92%  | 94%  | 96%  |
| 40 years  | 2%    | 4%    | 6%    | 8%    |     | 10%   | 18%   | 26%   | 33%   | 40%   | 45%   | 51%   |     | 55% | 70% | 80% | 87% | 92%  | 95%  | 96%  | 98%  | 99%  |
| 50 years  | 2%    | 5%    | 7%    | 10%   |     | 12%   | 22%   | 31%   | 39%   | 47%   | 53%   | 59%   |     | 64% | 78% | 87% | 92% | 95%  | 97%  | 98%  | 99%  | 99%  |
| 60 years  | 3%    | 6%    | 9%    | 11%   |     | 14%   | 26%   | 36%   | 45%   | 53%   | 60%   | 65%   |     | 70% | 84% | 91% | 95% | 98%  | 99%  | 99%  | 100% | 100% |
| 70 years  | 3%    | 7%    | 10%   | 13%   |     | 16%   | 30%   | 41%   | 51%   | 59%   | 65%   | 71%   |     | 76% | 88% | 94% | 97% | 99%  | 99%  | 100% | 100% | 100% |
| 80 years  | 4%    | 8%    | 11%   | 15%   |     | 18%   | 33%   | 45%   | 55%   | 63%   | 70%   | 76%   |     | 80% | 91% | 96% | 98% | 99%  | 100% | 100% | 100% | 100% |
| 90 years  | 4%    | 9%    | 13%   | 16%   |     | 20%   | 36%   | 49%   | 60%   | 68%   | 74%   | 80%   |     | 84% | 94% | 97% | 99% | 100% | 100% | 100% | 100% | 100% |
| 100 years | 5%    | 10%   | 14%   | 18%   |     | 22%   | 39%   | 53%   | 63%   | 72%   | 78%   | 83%   |     | 87% | 95% | 98% | 99% | 100% | 100% | 100% | 100% | 100% |

How much do you lose to annual fees after many years?

**Example**: If you buy an investment with an annual fee of 0.10%, and do not touch the investment for 40 years, you lose 4% to annual fees.

- The above percentage agrees with a result from user "Lobster," who started the following thread on [Bogleheads](https://www.bogleheads.org/) on 2017-04-20: [Visualizing the devastating impact of fees](https://www.bogleheads.org/forum/viewtopic.php?f=10&t=217026). User "Lobster" linked to a [Google Sheets spreadsheet](https://docs.google.com/spreadsheets/d/1e84iEblhPhdtWuOCR25v1M96ug6IHwGU8FelxJ8M-vY/edit#gid=1654711040) which has a column chart and which has a percentage of 3.92%.
- Note that $3.92% = 1 - (1 - 0.10%)^{40}$.

**Example**: If you buy an investment with an annual fee of 2%, and do not touch the investment for 10 years, you lose 18% to annual fees.

- The above percentage agrees with a result from Richard A. Howard, on his web site [buyupside](https://buyupside.com/calculators/feesdec07.htm). We boldface the important text:

  

> Assume that you invested \$10,000, held it for **10 years** at a 6 percent annual rate of return. Paying no fees, you would have \$17,908.48. **With a two percent annual fee,** you would have \$14,632.53, **an 18.29 percent reduction** due to fees.

- Note that $18.29% = 1 - (1 - 2%)^{10}$.

**Example**: If you buy an investment with an annual fee of 2%, and do not touch the investment for 30 years, you lose 45% to annual fees.

- The above percentage agrees with a result from Richard A. Howard, on his web site [buyupside](https://buyupside.com/calculators/feesdec07.htm). We boldface the important text:

  

> Now take the same \$10,000 and hold it for **30 years** at 6 percent return. With no fees, you would have \$57,434.91. **With a two percent annual fee,** you would accumulate \$31,329.84, **a 45.45 percent reduction.** So the two percent annual fee cut your total return almost in half!

- Note that $45.45% = 1 - (1 - 2%)^{30}$.

**Example**: If you buy an investment with an annual fee of 2%, and do not touch the investment for 50 years, you lose 64% to annual fees.

- The above percentage agrees approximately with a result from [John Bogle](../geral/john-bogle-f1fb.md), the founder of [Vanguard](https://about.vanguard.com/), in an [interview](https://www.cfr.org/event/conversation-john-c-bogle) on 2017-11-28. We boldface the important text:

  

> And so if you’re in the market for a lifetime, and you earn a—don’t hold me to this—I think I just did maybe **50 years.** And you earn, let’s say, a 7 percent return, you’ll end up with, say, \$30 per dollar, something like that, invested. And if you do it and earn 5 percent, that’s the 7 percent in the market, less than **2 percent playing the game,** you end up with \$10. So **you’ve given up two-thirds of your return**—\$30 versus \$10.

- Note that $64% = 1 - (1 - 2%)^{50}$.

The following examples do not use the above table, but they use the formula which we mentioned earlier.

**Example**: If you buy an investment with an annual fee of 2%, and do not touch the investment for 25 years, you lose 40% to annual fees.

- The above percentage agrees with a result from [Vanguard](https://about.vanguard.com/) on their web page [Don't let high costs eat away your returns](https://investor.vanguard.com/investing/how-to-invest/impact-of-costs). We boldface the important text:

  

> Imagine you have \$100,000 invested. If the account earned 6% a year for the next **25 years** and had no costs or fees, you'd end up with about \$430,000. If, on the other hand, you paid 2% a year in costs, after 25 years you'd only have about \$260,000. That's right: **The 2% you paid every year would wipe out almost 40% of your final account value.** 2% doesn't sound so small anymore, does it?

- Note that $40% = 1 - (1 - 2%)^{25}$.

**Example**: If you buy an investment with an annual fee of 2.5%, and do not touch the investment for 65 years, you lose 81% to annual fees.

- The above percentage agrees approximately with a result from [John Bogle](../geral/john-bogle-f1fb.md), the founder of [Vanguard](https://about.vanguard.com/), in an [interview](https://www.pbs.org/wgbh/pages/frontline/retirement/interviews/bogle.html) on 2006-02-07 with the documentary program [Frontline](https://www.pbs.org/show/frontline/). We boldface the important text:

  

> If you invest \$1,000 at the beginning of that time and earn 8 percent, that \$1,000 will grow in that **65-year period** to around \$140,000. Now, **the financial system** -- the mutual fund system in this case -- **will take about two and a half percentage points** out of that return, so you will have a gross return of 8 percent, a net return of 5.5 percent, and your \$1,000 will grow to approximately \$30,000. One hundred ten thousand dollars goes to the financial system and \$30,000 to you, the investor. Think about that. That means **the financial system** put up zero percent of the capital and took zero percent of the risk and **got almost 80 percent of the return,** and you, the investor in this long time period, an investment lifetime, put up 100 percent of the capital, took 100 percent of the risk, and got only a little bit over 20 percent of the return.

- Note that $81% = 1 - (1 - 2.5%)^{65}$.

## Formula proof

Below, we prove the formula which we mentioned earlier.

- Assume that you buy an investment and do not touch it for $n$ years.
- Assume that the investment has an annual fee $f$, expressed as a percentage.
- Assume that the annual fee is taken once per year, at the end of each year.
- Temporarily imagine that the annual fee is zero and that your investment grows for $n$ years. The final value of your investment---consider it as "100%."
- What percentage of your investment do you lose to annual fees? The answer is $1 - (1 - f)^{n}$.

Proof.

- Let $P$ be your principal at the start of year 1.

&nbsp;

- Let $r_{i}$ be the investment's annual return in year $i$.

&nbsp;

- At the end of year 1, you will have $P(1 + r_{1})(1 - f).$

&nbsp;

- At the end of year 2, you will have $P(1 + r_{1})(1 - f) \times (1 + r_{2})(1 - f).$

&nbsp;

- At the end of year 3, you will have $P(1 + r_{1})(1 - f) \times (1 + r_{2})(1 - f) \times (1 + r_{3})(1 - f).$

&nbsp;

- At the end of year $n$, you will have $P(1 + r_{1})(1 - f) \times (1 + r_{2})(1 - f) \times (1 + r_{3})(1 - f) \times \cdots \times (1 + r_{n})(1 - f).$
- Let $I$ be the last value above. $I$ stands for "investment value."

&nbsp;

- Temporarily imagine that the annual fee is zero: $f = 0$. Substitute this into the expression for $I$, getting $P(1 - r_{1})(1 - r_{2})(1 - r_{3}) ... (1 - r_{n})$.
- Let $M$ be the last value above. $M$ stands for "max value of investment." Assume that $M$ is not zero. Later, we will divide by $M$.

&nbsp;

- Note that $I/M = (1 - f)(1 - f)(1 - f) ... (1 - f) = (1 - f)^{n}.$ This is the percentage of your investment that you keep.

&nbsp;

- Therefore the percentage of your investment that you lose to annual fees is $1 - I/M = 1 - (1 - f)^{n}.$

## Generalized formula

We can generalize our above formula. We allow the years to have possibly different annual fees. The formula statement becomes:

- ...
- Assume that the investment has $n$ annual fees $f_{1}$, $f_{2}$, $f_{3}$, ..., $f_{n}$, where each fee is a percentage.
- ...
- What percentage of your investment do you lose to annual fees? The answer is $1 - (1 - f_{1})(1 - f_{2})(1 - f_{3}) ... (1 - f_{n})$.

The proof of the generalized formula is similar to the proof of the original formula.

## More related work

On 2011-10-28, in the Vanguard blog post [Stopping the silent killer of returns](https://web.archive.org/web/20161110064941/http://vanguardblog.com/2011/10/28/stopping-the-silent-killer-of-returns/), Dr. John Ameriks posted a table, which we recreate below. Most of his values agree with ours, if we ignore the minus signs. However, he used a different formula: $1-(1+c)^{-T}$, where $c$ is an annual fee (possibly "c" stands for "cost"), and $T$ is the number of years (possibly "T" stands for "time"). This formula is discussed in a thread on [Bogleheads](https://www.bogleheads.org/) which was started by user "Lobster" on 2017-04-20: [Visualizing the devastating impact of fees](https://www.bogleheads.org/forum/viewtopic.php?f=10&t=217026). In that thread, users "Kevin M" and "#Cruncher" ("number cruncher") think that this formula is related to how mutual funds calculate the annual fee as a daily fee.

**Cumulative impact of fees on ending wealth at various time horizons**

| Fee      | 0.10% | 0.25% | 0.50%  | 1.00%  | 2.00%  | 3.00%  |
|----------|-------|-------|--------|--------|--------|--------|
| 3 years  | −0.3% | −0.7% | −1.5%  | −2.9%  | −5.8%  | −8.5%  |
| 5 years  | −0.5% | −1.2% | −2.5%  | −4.9%  | −9.4%  | −13.7% |
| 10 years | −1.0% | −2.5% | −4.9%  | −9.5%  | −18.0% | −25.6% |
| 20 years | −2.0% | −4.9% | −9.5%  | −18.0% | −32.7% | −44.6% |
| 30 years | −3.0% | −7.2% | −13.9% | −25.8% | −44.8% | −58.8% |
| 40 years | −3.9% | −9.5% | −18.1% | −32.8% | −54.7% | −69.3% |
|          |       |       |        |        |        |        |

Annual fee rate

On 2018-02-26, on the blog post [How Much Of Your Total Returns Are Lost To Fees?](https://www.wallstreetphysician.com/much-total-returns-lost-fees/), blogger "Wall Street Physician" posted a table, which we recreate below. The values differ somewhat from ours, possibly because of differences in rounding, or because of other reasons.

| Fee      | 1%  | 2%  | 3%  | 4%  |
|----------|-----|-----|-----|-----|
| 10 years | 9%  | 17% | 25% | 31% |
| 20 years | 17% | 31% | 43% | 53% |
| 30 years | 24% | 43% | 57% | 68% |
| 40 years | 31% | 53% | 68% | 78% |
|          |     |     |     |     |

Fees  
(Calculations assume 8% return)
