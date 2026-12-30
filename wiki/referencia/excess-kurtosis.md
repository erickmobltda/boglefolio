---
titulo: "Excess kurtosis"
fonte: "https://www.bogleheads.org/wiki/Excess_kurtosis"
revisado_em: "2025-06-20"
licenca: "CC BY-SA 4.0"
uso_no_brasil: "direto"
categorias: ["glossary", "portfolio risk management"]
---

# Excess kurtosis

**Kurtosis** is a measure of whether the data in a data set are heavy-tailed or light-tailed relative to a normal distribution. That is, data sets with high kurtosis tend to have heavy tails, or outliers. Data sets with low kurtosis tend to have light tails, or lack of outliers.[^1]

In computing kurtosis the formula used is μ4/σ4 where μ4 is Pearson’s fourth moment about the mean and sigma is the standard deviation.

The normal distribution (Gaussian) is found to have a kurtosis of three. The formula μ4/σ4 - 3 is the formula for **excess kurtosis**. We could then classify a distribution from its excess kurtosis:

- Mesokurtic distributions have excess kurtosis of zero.
- Platykurtic distributions (light tails) have negative excess kurtosis.
- Leptokurtic distributions (heavy tails) have positive excess kurtosis.[^2]

The mathematical formulas used in google/excel spreadsheet statistical functions that are used in wiki statistical spreadsheets:

- SKEW
- KURT

## See also

- [Skewness](skewness.md)
- [Standard deviation](standard-deviation.md)
- [Vanguard statistical data spreadsheets](../../arquivo/comunidade/vanguard-statistical-data-spreadsheets.md)

## External links

- [Google Definition of kurtosis](http://www.google.com/search?hl=en&q=define%3A+kurtosis&btnG=Search)
- [Gummy's Tutorial on Kurtosis](http://www.financialwisdomforum.org/gummy-stuff/kurtosis.htm) (includes skew), from [finiki](https://www.finiki.org/wiki/Gummy_stuff)

[^1]: [1.3.5.11. Measures of Skewness and Kurtosis](https://www.itl.nist.gov/div898/handbook/eda/section3/eda35b.htm), NIST

[^2]: [What Is Kurtosis in Statistics?](https://www.thoughtco.com/what-is-kurtosis-3126241), ThoughtCo
