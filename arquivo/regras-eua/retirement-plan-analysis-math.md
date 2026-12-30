---
titulo: "Retirement plan analysis (math)"
fonte: "https://www.bogleheads.org/wiki/Retirement_plan_analysis_%28math%29"
revisado_em: "2025-04-16"
licenca: "CC BY-SA 4.0"
uso_no_brasil: "nao"
categorias: ["iras"]
---

# Retirement plan analysis (math)

> **Arquivo:** conteúdo específico de outro país ou sem uso direto no Brasil. Não aplique a residente no Brasil.

**Retirement plan analysis (math)** contains supporting analysis and formula derivations for retirement plan-related articles, including [Traditional versus Roth](traditional-versus-roth.md) and [Roth conversion](roth-conversion.md).

**Notice:** This article is intended for *math enthusiasts* who want to understand the underlying details. Investors without a math background can safely skip this information.

## Relative value of contributions and conversions

*See also: [Roth IRA conversion#Whether to convert](roth-conversion.md)*

Define variables:

``` math
R = \text{Roth balance}
```
``` math
T = \text{Traditional balance}
```
``` math
C = \text{Roth-converted amount}
```
``` math
V = \text{Total value of tax-advantaged space}
```
``` math
A = \text{After-tax amount}
```
``` math
MTR_n = \text{marginal tax rate now}
```
``` math
MTR_w = \text{marginal tax rate at withdrawal}
```

The overall value of a change to tax-advantaged space is equal to:

``` math
\Delta V = \Delta T (1 - MTR_w) + \Delta R
```

Consider a given after-tax investment $`A`$ that can be contributed to a traditional account, a Roth account, or used to pay the taxes on a Roth conversion. When making a traditional contribution, the change in traditional balance is:

``` math
\Delta T = \frac{A}{(1 - MTR_n)}
```

Therefore, the change in value when making a traditional contribution is:

``` math
\Delta V_T = A \frac{(1 - MTR_w)}{(1 - MTR_n)}
```

When making a Roth *contribution*, the change in Roth balance is simply:

``` math
\Delta R = A
```

Therefore, the change in value when making a Roth contribution is:

``` math
\Delta V_R = A
```

When making a Roth *conversion*, the converted amount is:

``` math
C = \frac{A}{MTR_n}
```

Therefore, the change in value when making a Roth conversion is:

``` math
\Delta V_C = C - C(1 - MTR_w) = \frac{A}{MTR_n} - \frac{A}{MTR_n} \cdot (1 - MTR_w) = \frac{A}{MTR_n}(1 - (1 - MTR_w)) = A \frac{MTR_w}{MTR_n}
```

When $`MTR_n < MTR_w`$ (current marginal tax rate is *less than* predicted future marginal tax rate),

``` math
\Delta V_C > \Delta V_R > \Delta V_T
```

When $`MTR_n = MTR_w`$ (current marginal tax rate *equals* predicted future marginal tax rate),

``` math
\Delta V_C = \Delta V_R = \Delta V_T
```

When $`MTR_n > MTR_w`$ (current marginal tax rate is *greater than* predicted future marginal tax rate),

``` math
\Delta V_C < \Delta V_R < \Delta V_T
```

## Saver's Credit

*See also: [Traditional versus Roth#Saver's credit](traditional-versus-roth.md)*

Define variables:

``` math
MTR_{n, T} = \text{marginal tax rate now, for the traditional contribution, including Saver's Credit}
```
``` math
MTR_{n, R} = \text{marginal rate now of Saver's Credit for the Roth contribution}
```
``` math
MTR_w = \text{marginal tax rate for traditional contributions at withdrawal}
```
``` math
T = \text{traditional contribution}
```
``` math
R = \text{Roth contribution}
```
``` math
A = \text{after-tax cost of making retirement contributions (traditional or Roth)}
```
``` math
G = \text{growth factor of investments between now and withdrawal}
```
``` math
V = \text{after-tax value of retirement accounts}
```

For a fair comparison, the two take home pays must be equal:

``` math
A = T \cdot (1 - MTR_{n,T}) = R \cdot (1 - MTR_{n,R})
```

Solving for T and R in terms of A:

``` math
T = \frac{A}{1 - MTR_{n,T}}
```
``` math
R = \frac{A}{1 - MTR_{n,R}}
```

The after-tax value of retirement accounts for the two contribution options are:

``` math
V_T = \frac{A}{1 - MTR_{n,T}} \cdot G \cdot (1 - MTR_w)
```
``` math
V_R = \frac{A}{1 - MTR_{n,R}} \cdot G
```

Traditional contributions are preferred when the $`V_T > V_R`$

``` math
\frac{A}{1 - MTR_{n,T}} \cdot G \cdot (1 - MTR_w) > \frac{A}{1 - MTR_{n,R}} \cdot G
```

Canceling $`A`$ and $`G`$ (assumed to be the same in both cases), and solving for $`MTR_w`$:

``` math
\frac{1 - MTR_w}{1 - MTR_{n,T}} > \frac{1}{1 - MTR_{n,R}}
```

``` math
MTR_w < 1 - \frac{1 - MTR_{n,T}}{1 - MTR_{n,R}}
```

``` math
MTR_w < \frac{MTR_{n,T} - MTR_{n,R}}{1 - MTR_{n,R}}
```

## Maxing out retirement accounts

*See also: [Traditional versus Roth#Maxing out your retirement accounts](traditional-versus-roth.md)*

Define variables as follows:

``` math
MTR_n = \text{marginal tax rate now, for traditional contribution}
```
``` math
MTR_w = \text{marginal tax rate for traditional contributions at withdrawal}
```
``` math
MTR_{div} = \text{marginal tax rate on dividends}
```
``` math
MTR_{w,cg} = \text{marginal tax rate on capital gains at withdrawal}
```
``` math
C = \text {contribution (fixed dollar amount for traditional or Roth)}
```
``` math
G_T = \text {growth factor on traditional balance, before taxes}
```
``` math
G_R = \text {growth factor on Roth balance (tax-free)}
```
``` math
G_{Tx} = \text {growth factor on taxable balance, after taxes}
```
``` math
r_T = \text{total rate of return on the traditional balance}
```
``` math
r_R = \text{total rate of return on the Roth balance}
```
``` math
r_{Tx} = \text{total rate of return on the taxable balance}
```
``` math
y = \text{yield on the taxable balance}
```
``` math
v = \text{ratio of taxable balance to original balance}
```
``` math
b = \text{ratio of taxable basis to original balance}
```
``` math
t = \text{time}
```

When contributing a fixed dollar amount $`C`$ to either traditional or Roth accounts, investing the tax difference $`C \cdot MTR_n`$ in a taxable account, traditional contributions are preferred when:

``` math
C \cdot G_T \cdot (1 - MTR_w) + MTR_n \cdot C \cdot G_{Tx} > C \cdot G_R
```

Canceling $`C`$ and solving for $`MTR_w`$ gives:

``` math
MTR_w < \frac{MTR_n \cdot G_{Tx}}{G_T} - \frac{G_R}{G_T} + 1
```

Rather than plug in the formulas for these factors to create one large equation, it is easier to calculate each factor separately. Assuming annual compounding, the three growth factors can be calculated as follows:

``` math
G_T = (1 + r_T)^t
```
``` math
G_R = (1 + r_R)^t
```

Taking the equations [taxable account performance](taxable-account.md) and normalizing to $`V(0)`$ gives:

``` math
v = \frac{V(t)}{V(0)} = (1 + r_{Tx} - y \cdot MTR_{div})^t
```

and

``` math
b = \frac{B(t)}{V(0)} = 1 + \left ( \frac{ y \cdot (1-MTR_{div})}{r_{Tx} - y \cdot MTR_{div}} \right ) \cdot (v - 1)
```

``` math
G_{Tx} = v - (v - b) \cdot MTR_{w,cg}
```

Separate rates of return for traditional, Roth, and taxable accounts allow the comparison between different accounts (for example, IRA or 401(k)) with different investments and fees. Assuming the same investments and fees ($`r_T = r_R = r_{Tx} = r`$ and $`G_T = G_R`$), the equations simplifies somewhat to:

``` math
MTR_w < MTR_n \cdot \frac{v - (v - b) \cdot MTR_{w,cg}}{(1 + r)^t}
```

This formula was originally derived by forum member *FiveK* in a [forum post](https://www.bogleheads.org/forum/viewtopic.php?f=10&t=150516#p2773840).

### Selling appreciated investments

Define additional variables as follows:

``` math
MTR_{n,cg} = \text{marginal tax rate now, on capital gains}
```
``` math
f_b = \text{basis fraction of taxable investments sold now}
```

If an investor wants to contribute the maximum, but does not have enough cash flow or cash savings to cover the tax cost, appreciated [taxable](taxable-account.md) investments may be sold to generate the cash. Based on the equation above, the net proceeds of the investment sale must be worth $`C \cdot MTR_n`$ after taxes. A sold taxable investment will only be worth $`1-MTR_{n,cg}(1-f_b)`$ times the nominal value, so with this added assumption, traditional contributions are preferred when:

``` math
C \cdot G_T \cdot (1 - MTR_w) + \frac{MTR_n \cdot C}{1-MTR_{n,cg}(1-f_b)} \cdot G_{Tx} > C \cdot G_R
```

Canceling $`C`$ and solving for $`MTR_w`$ gives:

``` math
MTR_w < \frac{MTR_n}{1-MTR_{n,cg}(1-f_b)} \cdot \frac{G_{Tx}}{G_T} - \frac{G_R}{G_T} + 1
```

The growth factors are the same as above, except that the basis must be adjusted:

``` math
b = \frac{B(t)}{V(0)} = f_b + \left ( \frac{ y \cdot (1-MTR_{div})}{r_{Tx} - y \cdot MTR_{div}} \right ) \cdot (v - 1)
```

Assuming the same investments and fees ($`r_T = r_R = r_{Tx} = r`$ and $`G_T = G_R`$), the equations simplifies somewhat to:

``` math
MTR_w < \frac{MTR_n}{1-MTR_{n,cg}(1-f_b)} \cdot \frac{v - (v - b) \cdot MTR_{w,cg}}{(1 + r)^t}
```

## Employer match

*See also: [Traditional versus Roth#Employer match](traditional-versus-roth.md)*

Define variables as follows:

``` math
MTR_n = \text{marginal tax rate now, for traditional contribution}
```
``` math
MTR_w = \text{marginal tax rate for traditional contributions at withdrawal}
```
``` math
m = \text {employer match rate}
```
``` math
T = \text{traditional balance}
```
``` math
R = \text{Roth balance}
```
``` math
A = \text{after-tax cost of making retirement contributions (traditional or Roth)}
```
``` math
G = \text{growth factor of investments between now and withdrawal}
```
``` math
V = \text{after-tax value of retirement accounts}
```

When making a traditional contribution, the changes in the two types of balances will be:

``` math
\Delta T_T = \frac{A}{1 - MTR_n} \cdot (1 + m)
```
``` math
\Delta R_T = 0
```

When making a Roth contribution, the changes in the two types of balances will be:

``` math
\Delta T_R = A \cdot m
```
``` math
\Delta R_R = A
```

The after-tax values at withdrawal of the two contribution choices are:

``` math
\Delta V_T = \frac{A}{1 - MTR_n} \cdot (1 + m) \cdot G \cdot (1 - MTR_w)
```
``` math
\Delta V_R = A \cdot m \cdot G \cdot (1 - MTR_w) + A \cdot G
```

Traditional contributions are preferred when $`\Delta V_T > \Delta V_R`$:

``` math
\frac{A}{1 - MTR_n} \cdot (1 + m) \cdot G \cdot (1 - MTR_w) > A \cdot m \cdot G \cdot (1 - MTR_w) + A \cdot G
```

Canceling $`A`$ and $`G`$ (assumed to be the same in both cases):

``` math
\frac{1 - MTR_w}{1 - MTR_n} \cdot (1 + m) > m \cdot (1 - MTR_w) + 1
```

Solving for $`MTR_w`$ using a Computer Algebra System (CAS):

``` math
MTR_w < \frac{(1+m) \cdot MTR_n}{m \cdot MTR_n + 1}
```

### Employer match combined with Saver's Credit

The above equations can be modified to also include a Saver's Credit. When making a traditional contribution, the changes in the two types of balances will be:

``` math
\Delta T_T = \frac{A}{1 - MTR_{n,T}} \cdot (1 + m)
```
``` math
\Delta R_T = 0
```

When making a Roth contribution, the changes in the two types of balances will be:

``` math
\Delta T_R = \frac{A}{1 - MTR_{n,R}} \cdot m
```
``` math
\Delta R_R = \frac{A}{1 - MTR_{n,R}}
```

The after-tax values at withdrawal of the two contribution choices are:

``` math
\Delta V_T = \frac{A}{1 - MTR_n} \cdot (1 + m) \cdot G \cdot (1 - MTR_w)
```
``` math
\Delta V_R = A \cdot m \cdot G \cdot (1 - MTR_w) + A \cdot G
```

Traditional contributions are preferred when $`\Delta V_T > \Delta V_R`$:

``` math
\frac{A}{1 - MTR_{n,T}} \cdot (1 + m) \cdot G \cdot (1 - MTR_w) > \frac{A}{1 - MTR_{n,R}} \cdot m \cdot G \cdot (1 - MTR_w) + \frac{A}{1 - MTR_{n,R}} \cdot G
```

Canceling $`A`$ and $`G`$ (assumed to be the same in both cases):

``` math
\frac{1 - MTR_w}{1 - MTR_{n,T}} \cdot (1 + m) > \frac{m \cdot (1 - MTR_w) + 1}{1 - MTR_{n,R}}
```

Solving for $`MTR_w`$ using a Computer Algebra System (CAS):

``` math
MTR_w < \frac{(1+m) \cdot (MTR_{n,T} - MTR_{n,R})}{m \cdot (MTR_{n,T} - MTR_{n,R}) +1 - MTR_{n,R}}
```

## Conversions on estates subject to estate tax

*See also: [Traditional versus Roth#Estate planning](traditional-versus-roth.md)*

Define variables:

``` math
R = \text{Roth balance}
```
``` math
T = \text{Traditional balance}
```
``` math
A = \text{After-tax balance}
```
``` math
C = \text{Roth-converted amount}
```
``` math
V_h = \text{Total value of estate to heirs after-tax}
```
``` math
MTR_n = \text{marginal tax rate now}
```
``` math
MTR_e = \text{marginal tax rate on estate}
```
``` math
MTR_h = \text{marginal tax rate on heirs}
```

When a Roth conversion is performed on assets, during the owner's life on assets expected to be subject to estate tax, and the taxes can be paid from after-tax assets, the net effect on types of assets are as follows:

``` math
\Delta T = -C
```

``` math
\Delta R = +C
```

``` math
\Delta A = -C \cdot MTR_n \cdot (1 - MTR_e)
```

The change in after-tax value of the estate to heirs will be as follows:

``` math
\Delta V_h = \Delta T \cdot (1 - MTR_h) + \Delta R + \Delta A = -C \cdot (1 - MTR_h) + C - C \cdot MTR_n \cdot (1 - MTR_e)
```

``` math
\Delta V_h = C \cdot ((MTR_h - 1) + 1 + MTR_n \cdot (MTR_e - 1)) = C \cdot (MTR_h + MTR_n \cdot (MTR_e - 1))
```

It follows that Roth conversions increase the value of the after-tax value of the estate if:

``` math
MTR_h + MTR_n \cdot (MTR_e - 1) > 0
```

or

``` math
MTR_h > MTR_n \cdot (1 - MTR_e)
```

## Effective interest rate of retirement plan loans

Define variables:

``` math
R = \text{retirement plan balance (pre-tax)}
```
``` math
RL = \text{retirement plan loan balance}
```
``` math
L = \text{regular loan balance}
```
``` math
P = \text{payment amount}
```
``` math
r_R = \text{expected rate of return for retirement plan investments}
```
``` math
r_{RL} = \text{interest rate on retirement plan loan}
```
``` math
r_L = \text{interest rate on regular loan}
```
``` math
G_R = \text{growth factor on retirement plan investments}
```
``` math
G_{RL} = \text{growth factor on retirement plan loan}
```
``` math
G_L = \text{growth factor on regular loan}
```
``` math
\tau_R = \text{marginal tax rate on future retirement plan withdrawals}
```
``` math
t = \text{time}
```

Assume the investor has both a retirement plan loan with balance $`RL`$ with interest rate $`r_{RL}`$, and a regular loan with balance $`L`$ with an interest rate $`r_L`$, the interest on which is not tax-deductible. The retirement plan has a starting balance $`R`$, net of the loan, and the investments within the plan are expected to grow at a rate of $`r_R`$.

The investor has a lump-sum payment $`P`$ available, which can either be applied to the regular loan, or the retirement plan loan. If applied to the regular loan, the retirement plan loan and balance remain $`RL`$ and $`R`$ respectively, and the regular loan balance becomes $`L-P`$. If applied to the retirement plan loan, the retirement loan balance becomes $`RL-P`$, the retirement plan balance becomes $`R+P`$, and the regular loan balance remains $`L`$.

In either case, assume no additional payments are made, and the balances grow at their respective rates until time $`t`$, when the retirement loan becomes due and the outstanding balance is paid back into the plan. The better choice of payment will be the one that has the higher future value, net of loan repayments and taxes on the retirement plan withdrawals, which will be at a rate $`\tau_R`$.

To simplify, define the growth factors on the three balances as:

``` math
G_R = (1 + r_R)^t
```

``` math
G_{RL} = (1 + r_{RL})^t
```

``` math
G_L = (1 + r_L)^t
```

The future value of the regular loan repayment option will be:

``` math
[R \cdot G_R + RL \cdot G_{RL} ] \cdot (1 - \tau_R) - RL \cdot G_{RL} - (L - P) \cdot G_L
```

The future value of the retirement loan repayment option will be:

``` math
[(R + P) \cdot G_R + (RL - P) \cdot G_{RL} ] \cdot (1 - \tau_R) - (RL - P) \cdot G_{RL} - L \cdot G_L
```

To find the effective interest rate of the retirement plan loan, we can set these two values equal to each other, and find the interest rate of a regular loan (whether the investor actually has one or not) that would give the same future value as a retirement loan payment.

Expanding the regular loan payment option:

``` math
[R \cdot G_R + RL \cdot G_{RL} ] \cdot (1 - \tau_R) - RL \cdot G_{RL} - L \cdot G_L + P \cdot G_L
```

Expanding the retirement loan payment option:

``` math
[R \cdot G_R + P \cdot G_R + RL \cdot G_{RL} - P \cdot G_{RL} ] \cdot (1 - \tau_R) - RL \cdot G_{RL} + P \cdot G_{RL} - L \cdot G_L
```

Canceling terms that appear on both sides:

``` math
P \cdot G_L = [P \cdot G_R - P \cdot G_{RL} ] \cdot (1 - \tau_R) + P \cdot G_{RL}
```

Canceling $`P`$, as it appears in all terms, and setting $`G_{eff} = G_L`$:

``` math
G_{eff} = G_{RL} + [G_R - G_{RL} ] \cdot (1 - \tau_R)
```

Finally, the effective after-tax rate of return is:

``` math
r_{eff} = {G_{eff}}^{(\frac{1}{t})} - 1
```

Note that for tax rate values $`0<=\tau_R<1`$, the effective interest rate is $`r_{RL}<r_{eff}<=r_R`$, but the result is non-linear (that is, a 50% tax rate does not give an effective interest rate halfway between $`r_{RL}`$ and $`r_R`$.
