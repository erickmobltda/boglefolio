---
titulo: "Insurance theory"
fonte: "https://www.bogleheads.org/wiki/Insurance_theory"
revisado_em: "2026-09-13"
licenca: "CC BY-SA 4.0"
categorias: ["insurance"]
---

# Insurance theory

**Aviso (notice):** This article is intended for *math enthusiasts* who want to understand the underlying details. Investors without a math background can safely skip this information.

*Para additional information, ver [wikipedia:Insurance](https://www.bogleheads.org/wiki/wikipedia%3AInsurance).*

This article describes some of the theoretical background behind both property-casualty insurance (auto insurance, homeowner's insurance, etc.), health insurance, term life insurance, and insurance-based investing products (permanent [life insurance](../geral/life-insurance-9605.md) and some [annuities](../geral/annuity-778f.md)).

## Normal insurance

### Expected value

When analyzing situations with multiple possible random outcomes, the concept of [expected value](https://www.bogleheads.org/wiki/wikipedia%3AExpected_value) is a good place to start. In general terms, expected value is the *average* outcome you can expect. For a situation with discrete possible outcomes, the expected value can be calculated by multiplying the probability of each outcome by the value of that outcome, then adding up those numbers (probability × value) for all possible outcomes. For example, in a game where a fair coin is flipped, and if it shows heads you would be paid \$20, and if it shows tails you would be paid \$10, the expected value of this game could be calculated as follows:

| Outcome   | Probability | Value | P × V    |
|-----------|-------------|-------|----------|
| Heads     | 50%         | \$20  | \$10     |
| Tails     | 50%         | \$10  | \$5      |
| **TOTAL** | 100%        | \-    | **\$15** |

The expected value of this game is \$15, which is average amount of money you could expect to win if you played the game many times. (Note, though, that any one instance of this game *can't* pay \$15; it can only pay \$20 or \$10.) For this particular game, it would be reasonable for most people to play the game if it cost less than \$15, unreasonable to play if it cost more than \$15, and theoretically you would break even if it cost exactly \$15.

Applying this concept to the decision of whether to buy insurance, recall from [insurance economics](../geral/insurance-e314.md) that because insurance companies must pay not only claims payments, but also administrative costs and profit, from the pool of premium payments collected, the expected value of an insurance contract must necessarily be negative (assuming the insurance company can reasonably estimate your risk of a loss). For example, say you are purchasing a flat-screen TV for \$600 and are offered an extended warranty for an additional \$129.99 that will replace the TV if it breaks within the first three years of ownership. Let's further assume the probability of this occurrence is 10%. If you don't buy the extended warranty and the TV breaks, you will have to spend an additional \$600 to buy a new one. The expected value (expected *cost*, because the expected value is negative) of purchasing the TV without the warranty is:

| Outcome          | Probability | Value    | P × V      |
|------------------|-------------|----------|------------|
| TV doesn't break | 90%         | -\$600   | -\$540     |
| TV breaks        | 10%         | -\$1,200 | -\$120     |
| **TOTAL**        | 100%        | \-       | **-\$660** |

The expected value of buying the TV with the extended warranty is simply -\$729.99 (the \$600 cost of the TV plus the \$129.99 cost of the extended warranty), because that is the cost whether the TV breaks or not. Because the expected value of *not* purchasing the extended warranty is higher (less negative) than purchasing the warranty, that is (usually) the better choice.

If purchasing insurance is always a negative expected value (again assuming the insurance company can reasonably estimate your risk of a loss), why should anyone ever purchase insurance? Considering the concept of utility can provide some insight.

### Expected utility

Consider that you are offered a similar coin-flipping game to the one above, except that if the coin turns up heads you are paid \$3 billion, and if the coin turns up tails you get nothing. The expected value of this game is \$1.5 billion. If you are given a choice of playing this game, or receiving a \$1 billion payment outright, which would you choose? Most people would take the guaranteed \$1 billion, even though it has a \$500 million lower expected value. This preference can be explained by adding the concept of [utility](https://www.bogleheads.org/wiki/wikipedia%3AUtility), defined as how *useful* the money is to you. Utility theory is a complex subject within the field of [behavioral economics](https://www.bogleheads.org/wiki/wikipedia%3ABehavioral_economics), but we can apply some simple ideas to the study of insurance. When considering the utility of money, two concepts tend to be true for most people:

- Increasingly larger increases in wealth provide increasingly small increases in utility ([marginal utility](https://www.bogleheads.org/wiki/wikipedia%3AMarginal_utility)). A \$1 million payment to a billionaire is much less useful to them than the same payment to someone who is nearly broke.
- Increasingly larger *decreases* in wealth provide increasingly larger decreases in utility. To most people, losing \$10 is merely an annoyance, but losing your *last* \$10 means makes the difference between eating and going hungry. Losing most of your bankroll can be financially crippling - your time will be spent worrying about how to feed and house yourself, you won't have transportation which makes it harder to earn money, etc.

These concepts can be incorporated into a *utility function.* Although perfectly describing any one person's utility function is impossible, we can use a simple curve that has these properties, and takes into account the person's *bankroll*, a rough measure of their available assets:

$$u(\Delta v) = ln \left ( \frac{\Delta v}{B} + 1 \right ) \cdot B$$

where

$$u = \text{change in utility}$$  
$$\Delta v = \text{change in value (dollars)}$$  
$$B = \text{bankroll}$$

This function is based on the [natural logarithm](https://www.bogleheads.org/wiki/wikipedia%3ANatural_logarithm) function,[^1] and has a few notable properties:

- Changes in value (positive or negative) that are small compared to your bankroll have a utility very close to their value. For example, with $B = $1M$, $u($10) = $9.99995$.
- Large increases in value give diminishing marginal utility. For example, with $B = $1M$, $u($1M) = $693,147$, and $u($2M) = $1,098,612$, only $$405,465$ more than $u($1M)$.
- Large decreases in value give increasingly larger decreases in marginal utility. For example, with $B = $1M$, $u(- \!$500k) = - \! $693,147$, $u(- \! $900k) = - \! $2,302,585$, and $u(- \! $1M) = - \! \infty$. A utility of negative infinity may not be completely realistic given the existence of bankruptcy laws and government support programs.
- This function is only useful for comparing different changes for a single individual, not for comparing changes between different individuals.

You can use this function to help decide whether to purchase insurance on your home. Let's say your bankroll is \$1M, and the value of your house and contents is \$600,000. The chance of your house burning down in any given year is 0.1% (1 in 1,000), and the cost of a fire insurance policy is \$800/year.[^2] The expected utility of *not* buying the fire insurance policy can be calculated as follows:

| Outcome                 | Probability | Value      | Utility    | P × U         |
|-------------------------|-------------|------------|------------|---------------|
| House doesn't burn down | 99.9%       | \$0        | \$0        | \$0           |
| House burns down        | 0.1%        | -\$600,000 | -\$916,291 | -\$916.29     |
| **TOTAL**               | 100%        | \-         | \-         | **-\$916.29** |

The expected utility of buying the policy is just the utility of an \$800 loss, because that's the total cost whether the house burns down or not, and can be calculated as:

$$u(- \! $800) = ln \left ( \frac{- \! $800}{$1M} + 1 \right ) \cdot $1M = - \! $800.32$$

The utility is very close to the cost, because the cost is small compared to the total bankroll. As the expected utility of buying the policy is larger (less negative) than not buying it, the better choice is to buy the fire insurance. But, the numbers are pretty close. If you grow your bankroll to \$1.5M, the expected utility of not buying the policy increases to -\$-766.24, and it would no longer be better to buy the policy. As this utility function is only a very rough approximation of your preferences, it's only meant to give a general idea of the trade-offs when buying insurance, and how increasing bankroll and ability to self-insure makes insurance less valuable. This analysis also ignores the peace of mind from knowing you won't have to possibly pay for a new house out-of-pocket, which could be a factor in the decision.

### Likely events

Insurance works well covering you for unlikely losses that would be financial catastrophes. What about events that are not so unlikely? In the example above, if the chance of the house burning down were 40% rather than 0.1%, and assuming the same \$1M bankroll, the expected utility of not buying insurance would look like:

| Outcome                 | Probability | Value      | Utility    | P × U          |
|-------------------------|-------------|------------|------------|----------------|
| House doesn't burn down | 60%         | \$0        | \$0        | \$0            |
| House burns down        | 40%         | -\$600,000 | -\$916,291 | -\$366,516     |
| **TOTAL**               | 100%        | \-         | \-         | **-\$366,516** |

If we assume that the insurance company is able to accurately model this risk, and has a (very good) loss ratio of 75%, the annual premium would be \$320,000 (= \$600,000 × 40% / 75%).

$$u(- \! $320,000) = ln \left ( \frac{- \! $320,000}{$1M} + 1 \right ) \cdot $1M = - \! $385,662$$

You would be slightly worse-off buying insurance than not. For likely events, a high percentage of the time the insurer is just going to return your money back to you, but some money must necessarily be lost in the round-trip because of operating expenses and profit. So, you are better off self-insuring. Common of examples of insurance for likely events are extended warranties for cars, home warranties, and tire road hazard coverage. Permanent life insurance can also be thought of as insurance for an event that is guaranteed to happen (the insured's death), and for this reason it's not generally recommended. If you need life insurance coverage, purchase term insurance to cover your younger years when you have limited assets and the chance of death is low, and invest the difference in premium yourself.

### Accuracy of risk estimation

So far, we have assumed that the insurer is able to perfectly predict the risk of a loss. In reality, no risk prediction can be perfect, but insurers invest a lot of effort into predicting risks. If they underestimate the risk, they may not be able to afford to pay out the claims and risk insolvency. If they over-estimate the risk, they will price themselves out of the market. That's why insurers look at things like your driving record when selling auto insurance, your zip code when selling homeowner's insurance (used to estimate risks like fires, hurricanes, and floods), and your health with selling life insurance. You may have reasons to think an insurer is underestimating your risk of loss, and if so, you could come out ahead (in terms of both [expected utility](#Expected_utility "wikilink") and [expected value](#Expected_value "wikilink")) by buying the policy. In reality, it's very hard to know in advance if you have outsmarted the insurer's team of actuaries.

One area where you can check your estimation of risk is when choosing [deductibles](../geral/insurance-e314.md). Suppose you are purchasing homeowner's insurance and are offered two choices of deductible:

| Deductible | Annual premium |
|------------|----------------|
| \$1,000    | \$4,000        |
| \$2,500    | \$3,600        |

If we assume you will only face large (more than \$2,500) losses, you will pay an extra \$1,500 for each loss and save \$400/year in premiums, so you will come out ahead with the higher deductible if losses occur less often than 3.75 years (= \$1,500 / \$400/year). For most homeowners, that seems likely, so the higher deductible is probably the better choice. If the higher deductible only saved \$100/year in premium, it would be worth it if losses occurred less often than 15 years (= \$1,500 / \$100/year), and it would be more reasonable to choose the lower deductible.

## Insurance-based investing

*Ver tambem: [Insurance-based investing](../geral/insurance-based-investing-3e96.md)*

Many insurance-based investing products, especially permanent [life insurance](../geral/life-insurance-9605.md) and [variable annuities](../geral/variable-annuity-61e1.md), are advertised as providing insurance against the risk of long-term investment performance. While this is a real risk that investors need to manage - investment under-performance could threaten or prevent you from reaching retirement or other financial goals - insurance companies are poorly set up to insure against this risk. Bogleheads-style investors should generally **avoid insurance-based investing products**, except in certain specified cases.[^3]

Insurance is best when insuring against a large low-likelihood financial loss that is relatively easy for the insurance company's actuaries to statistically predict. For example, among a large pool of insured drivers, car accidents happen at a low and steady rate that is comparatively easy to predict. The losses are also comparatively easy to predict - the average cost to repair a car is well-known, and while high-loss liability claims will occur too, the frequency of these claims is also known. The result is that a driver with a reasonably clean driving record can insure their car and their liability for causing property damage and injury to others (even against large claims) for a reasonable premium. And, they can have high confidence that if they have even a large claim, the insurance company will have the financial wherewithal to pay it.

Insurance companies do not like risks that can affect a large fraction of their pool of insured at one time, because it could wipe them out financially and cause them to default on claims. For this reason, insurance for floods, hurricanes, wildfires, earthquakes, and similar perils is often sold separately or not covered at all. Insurance contracts often exclude acts of war and terrorism for the same reason, and because these perils are practically impossible to predict. Even if you could purchase insurance for these widespread and unpredictable losses, you may not want to - you might end up paying large premiums for many years, only to have the insurer default on your claim should such a risk materialize.

Long-term investment performance is a risk that is very hard for an insurer to properly insure against. It is difficult to predict, if it manifests it will affect everyone in the insurance pool, and the "losses" could potentially be millions of dollars per insured. The insurer needs to collect large premiums and can only guarantee low rates of return. They typically invest their assets in low-risk investments like investment-grade corporate and treasury bonds, the same or very similar to investments you can buy directly through one of many online brokers. They charge high fees and have to pay their sales agents large commissions, both of which must come out of your expected returns. And, in the worst case of severe macroeconomic problems, there is a high risk that the insurer would not have the assets to guarantee your return, even considering backing from state guarantee associations and other backers, all of which also have finite resources which will also be impacted by the same economic problems. These products can only insure against the narrow range of situations where the long-term investment performance is less than a mix of traditional investments purchased directly, but not so bad that it causes the insurer to default.

When you are investing — trying to grow your assets as fast as possible for a given level of risk — you are better off taking the investment risk yourself, rather than to try to transfer it to an insurance company. You will end up taking most of the investment risk anyway, whether you want to or not, and you will give up a large amount your potential future return by adding a middle-man. Remember, insurance companies have no real mechanism to generate returns on their own.[^4] For the most part, they can only invest premium payments in publicly available or similar investments. If you are looking for guaranteed investment performance, buying government-backed bonds ([treasury bonds](https://www.bogleheads.org/wiki/treasury_bonds), [TIPS](https://www.bogleheads.org/wiki/TIPS), etc.) directly is generally considered to have the strongest guarantees, as governments have the power to raise tax revenue, backed ultimately by the use of force. As long as there are businesses earning a profit, and as long as businesses and governments are willing to pay interest to borrow money, you can expect to earn a reasonable rate of return with a [simple low-cost portfolio](../geral/three-fund-portfolio-9646.md) of traditional investments. You can tune your level of risk by adjusting your [asset allocation](../geral/asset-allocation-aced.md) between stocks and bonds.

If you are looking for protection against severe macroeconomic problems — world war, collapse of governments/infrastructure, large-scale natural disasters, etc. — you would be much better off investing in a bomb shelter, canned food, guns and ammunition, and the like than in a permanent life insurance contract or variable annuity, which would likely be worthless regardless of what guarantees the insurance company makes.

## Notes

## External links

- [Proposed wiki edits: Insurance, and Insurance-based investing](https://www.bogleheads.org/forum/viewtopic.php?t=469564)

[^1]: Logarithmic functions are commonly used in economics to model utility.

[^2]: If the policy were perfectly efficient, the premium would be \$600 (= \$600,000 × 0.1%). This policy has a [loss ratio](../geral/insurance-e314.md) of 75% (= \$600 / \$800), which is quite good. Also note that the premium is less than a typical homeowner's policy on a \$600,000 home, which also covers other things like the home's contents, loss of use, and liability.

[^3]: [Single Premium Immediate Annuities](../geral/immediate-fixed-annuity-4f66.md) (SPIAs) can be an exception to this general rule, because they insure partly against longevity, which is relatively easy for insurance companies to insure against, and because they are simple products sold as a commodity, and competition keeps prices down. Multi Year Guaranteed Annuities, another type of [immediate fixed annuity](../geral/immediate-fixed-annuity-4f66.md), are arguably a pure investment product and do not have the same theoretical problems discussed here. Despite theoretical problems, some other situations when insurance-based investing products may be valuable are discussed on the [main page](../geral/insurance-based-investing-3e96.md).

[^4]: Insurance companies have a couple of mechanisms for offering returns beyond those from the underlying investments. They can distribute some of the surrender fees from other policyholders who surrendered their policies early to existing policyholders. And, they can offer *mortality credits* when they have to pay out fewer life insurance claims from the insurance pool than they expected. However, it is difficult or impossible to know in advance whether you will benefit from these mechanisms, or be harmed by them - for example, if unforeseeable circumstances force you to cancel a policy early.
