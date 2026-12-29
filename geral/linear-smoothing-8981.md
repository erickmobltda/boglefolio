---
titulo: "Linear smoothing"
fonte: "https://www.bogleheads.org/wiki/Linear_smoothing"
revisado_em: "2025-12-30"
licenca: "CC BY-SA 4.0"
categorias: ["financial theory", "portfolios"]
---

# Linear smoothing

**Linear smoothing** is a method for valuing an asset. It is similar to a moving average. The moving average method takes the arithmetic average five days of market value. The result 'moves' depending on the valuation date.

Linear smoothing instead recognizes the gains and loss due to investment return over time. Over four years, it would recognize 25% from last year, 50% from two years before, 75% from three years before and 100% from four years before. It has two purposes: it reduces over-reliance on current market value; and it reduces the volatility of the resulting valuation.

## Calculation

The linear smoothing as approved by ERISA (automatic approval 15[^1]) adjusts for a single year of expected returns. The example below uses 7% expected returns and contributions at mid-year, compounding interest. The gain and loss at December 31 for Year 1 is (-8,480) = 196,500 – 204,980. Of this, 75% is recognized and 25 % is unrecognized (-2,120) = (-8,480) × 25%. The linear smoothed value is the market value at Year 4 less the sum of past unrecognized gains and loss 287,704 = 228,000 – (-2,120 + -5,781 + -51,803).

|                                              | Year 1  | Year 2   | Year 3   | Year 4  |
|----------------------------------------------|---------|----------|----------|---------|
| Market value as of January 1                 | 150,000 | 196,500  | 238,000  | 228,000 |
| Cash flow mid-year                           | 43,000  | 38,000   | 41,000   |         |
| Expected value as of December 31             | 204,980 | 249,563  | 297,071  |         |
| Gains and (loss) of December 31              | (8,480) | (11,563) | (69,071) |         |
| Unrecognized gains and (loss) of December 31 | (2,120) | (5,781)  | (51,803) |         |

Linear smoothing

## Desirable characteristics

There are many ways to value assets, each with their own merits and faults. For example, current market value, book value or moving average. The desirable characteristics of an asset valuation method should be:[^2]

- Achieves its objectives
- Tracks to market value
- Does not unduly deviate from market value
- Has a reasonable and logical relationship to market value
- Is generally free of any bias
- Has no undue influence on investment transaction decisions or vice versa
- Is consistent with the length of typical economic cycles

## Phase-in

Changing a valuation method is not something to take lightly. It should only happen infrequently, and with care. Instead of retroactively applying the method to the year before the valuation method is changed, apply a phase-in period. Say in the previous example year 2 was when you chose the linear smoothing valuation method. Year 2 market value as of January 1 would be fully recognized. The linear smoothing with phase-in as of Year 2 would rather be 285,584 = 228,000 – (-8,480 × 0% + -11,563 × 50% + -69,071 × 25%).

## Corridor

A corridor strategy can help to keep a closer relationship to market value. Any linear smoothed value above 120% of the current Market Value (MV) and under 80% would be capped at 80% × MV or 120% × MV. This corridor strategy will help improve tracking to market value, and more quickly recognize major changes in market valuation.

## Controversy

There are many articles that are critical of smoothing asset values.[^3][^4] The main concerns are transparency, time lag, and manipulation. The method is less transparent than using market value. It can confuse the unaware observer. Any gains and losses are recognized over time. For example, this means that the 2008 crash is recognized between 2009 and 2014. Between 2010 and 2014, it can seem surprising that the value of assets diminished while investments were up during the last year. Finally, actively changing the valuation method to best fit an objective generates an unwanted bias in asset valuation.

## References

[^1]: Paulette Tino, [Asset Valuation Methods under ERISA](https://www.soa.org/globalassets/assets/library/newsletters/pension-forum/2002/september/pfn0209.pdf), Society of Actuaries, Pension forum, volume 14, number 1, September 2002

[^2]: [Guidance on Asset Valuation Methods](https://www.cia-ica.ca/docs/default-source/2014/214100e.pdf), Canadian Institute of Actuaries, September 2014

[^3]: Ole-Kristian Hope, [Provocative Pension Accounting](http://sfmagazine.com/wp-content/uploads/sfarchive/2003/08/Provocative-Pension-Accounting.pdf), Institute of Management Accountants, August 2003

[^4]: Christine Wiedman, [Pension accounting the end of smoothing](https://iveybusinessjournal.com/publication/pension-accounting-the-end-of-smoothing/), Ivey Business School, April 2005 (link quebrado)
