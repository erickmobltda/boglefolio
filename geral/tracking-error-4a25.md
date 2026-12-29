---
titulo: "Tracking error"
fonte: "https://www.bogleheads.org/wiki/Tracking_error"
revisado_em: "2026-03-06"
licenca: "CC BY-SA 4.0"
categorias: ["glossary"]
---

# Tracking error

For a full discussion, see [Tracking Error: Definition, Factors That Affect It, and Example](https://www.investopedia.com/terms/t/trackingerror.asp)

**Tracking error** is the difference between the behavior of an asset's price and its benchmark price. It indicates that a hedge fund or a [mutual fund](../geral/mutual-fund-49ea.md) did not work as effectively as intended, creating an unexpected profit or loss instead. Funds report tracking errors as a "standard deviation percentage", which shows the difference between the return investors received and the benchmark the fund tracks.

Alternatively, *tracking error* is a measure of how closely a portfolio follows the index to which it is benchmarked. See [Tracking error](https://www.bogleheads.org/wiki/wikipedia%3ATracking_error) from Wikipedia for more, and [Evaluating fund managers](../geral/fama-and-french-three-factor-model-e59c.md) for an example application.

## Tracking error models

Tracking error is the dispersion of a portfolio's returns relative to its benchmark, expressed as the standard deviation of the portfolio's annualized *active return*.[^1] A portfolio built to match the benchmark index (for example, an [index fund](../geral/index-fund-b222.md)) and which always matches its benchmark's actual return (zero active returns) would have a tracking error of zero.

There are two types of tracking error models:

- Based on historical performance. Also called *backward-looking* or *ex post* tracking error.
- Predicted future performance. Also called *predicted* or *ex ante* tracking error.

Backward looking tracking error is useful to analyze fund manager performance. This model has little predictive value, and may be misleading if used that way.

A portfolio manager uses a forward-looking estimate of tracking error to accurately reflect the future portfolio risk. They do this using a *multifactor risk model*, containing the risks associated with the benchmark index. Managers use statistical analysis of historical returns in the benchmark index to obtain the factors and quantify their risk (involving variances and correlations). They then calculate the portfolio's current exposure to the various factors, and compare them to the benchmark's exposures to the factors, to calculate a forward-looking tracking error from the differential factor exposures and risks of the factors.

The forward-looking tracking error is useful in risk control and portfolio construction. Investors can evaluate "what-if" scenarios to optimize a portfolio within their selected risk level. Although there are no guarantees that the forward-looking tracking error will match the backward-looking historical error over a given period (for example, one year), the average of forward-looking tracking error estimates from different points during the year will be reasonably close to the backward-looking tracking error estimate at the end of the year.

## References

## External links

- [Tracking Error - how to estimate](https://www.bogleheads.org/forum/viewtopic.php?t=123424)

[^1]: Frank Fabozzi, *Equity Valuation and Portfolio Management*, John Wiley & Sons, 2011
