# Sample Size Guide

Reference for calculating sample sizes and test duration.

## Sample Size Fundamentals

### Required Inputs

1. **Baseline conversion rate**: Your current rate
2. **Minimum detectable effect (MDE)**: Smallest change worth detecting
3. **Statistical significance level**: Usually α = 0.05 (5%)
4. **Statistical power**: Usually 80% (β = 0.20)

### What These Mean

**Baseline conversion rate**: If your page converts at 5%, that's your baseline.

**MDE (Minimum Detectable Effect)**: The smallest improvement you care about detecting. Set this based on:
- Business impact (is a 5% lift meaningful?)
- Implementation cost (worth the effort?)
- Realistic expectations (what have past tests shown?)

**Significance level (α = 0.05)**: For the planned test and its assumptions, limits the long-run probability of rejecting a true null hypothesis to 5%. It is not the probability that an observed difference is “due to chance.” Repeated unadjusted looks or multiple comparisons do not retain that error rate. See the [ASA's interpretation guidance](https://www.amstat.org/asa/files/pdfs/p-valuestatement.pdf).

**Statistical power (80%)**: Means if there's a real effect of size MDE, you have 80% chance of detecting it.

---

## Two independent conversion rates

For a single two-sided, fixed-horizon comparison with equal allocation, use one binary outcome per independent randomized unit. Estimate the baseline from comparable eligible users. Choose a detectable absolute difference and power before collecting data. Decide separately what benefit would justify the cost and risk.

For example, a change from 5% to 6% is one percentage point or 20% relative lift. This Python example uses the pooled null variance and separate variances under the alternative. It approximates power by ignoring the far tail and rounds the required number in each group up. [Statsmodels sample size method](https://www.statsmodels.org/stable/generated/statsmodels.stats.proportion.samplesize_proportions_2indep_onetail.html)

```python
from math import ceil, sqrt
from statistics import NormalDist


def per_arm(baseline, target, alpha=0.05, power=0.80):
    if not (0 < baseline < 1 and 0 < target < 1 and baseline != target):
        raise ValueError("Use distinct conversion rates between zero and one")
    if not (0 < alpha < 1 and 0.5 < power < 1):
        raise ValueError("Check significance level and power")
    pooled = (baseline + target) / 2
    null_sd = sqrt(2 * pooled * (1 - pooled))
    alternative_sd = sqrt(baseline * (1 - baseline) + target * (1 - target))
    normal = NormalDist()
    required = normal.inv_cdf(1 - alpha / 2) * null_sd + normal.inv_cdf(power) * alternative_sd
    return ceil((required / abs(target - baseline)) ** 2)


print(per_arm(0.05, 0.06))
```

This gives **8,158 units per arm** or **16,316 total**. With 1,000 new eligible participants per day and full exposure, allow at least 17 days for enrollment. Add the agreed follow-up window for the last participant and account for relevant business cycles.

Use a method matched to the actual randomization unit and analysis for rare outcomes with few expected events, clustered assignments, unequal allocation, multiple comparisons, repeated looks or continuous outcomes. Record the method, settings and rounding so another reviewer can reproduce the plan.

## Duration Calculator

### Formula

```
Duration (days) = (Sample per variant × Number of variants) / (Daily traffic × % exposed)

For unequal allocation, calculate each arm separately:
Days per arm = Required sample for that arm / (Daily eligible traffic × Exposure fraction × Arm allocation fraction)
Total collection time = longest arm duration
```

Use fractions for exposure and allocation (50% = 0.5). Count eligible randomized units consistently with the sample-size calculation; repeat pageviews are not additional participants. The balanced formula assumes equal sample requirements and equal allocation.

### Examples

**Scenario 1: High-traffic page**
- Need: 10,000 per variant (2 variants = 20,000 total)
- Daily traffic: 5,000 visitors
- 100% exposed to test
- Duration: 20,000 / 5,000 = **4 days**

**Scenario 2: Medium-traffic page**
- Need: 30,000 per variant (60,000 total)
- Daily traffic: 2,000 visitors
- 100% exposed
- Duration: 60,000 / 2,000 = **30 days**

**Scenario 3: Low-traffic with partial exposure**
- Need: 15,000 per variant (30,000 total)
- Daily traffic: 500 visitors
- 50% exposed to test
- Effective daily: 250
- Duration: 30,000 / 250 = **120 days** (too long!)

### Timing and feasibility

Choose timing before launch. Cover relevant weekday, seasonal or billing patterns and account for delayed conversions. Monitor enrollment, distribution across arms, exposure failures and safety. Investigate unexpected shifts before reading lift. If the plan exceeds a viable time window, reduce the number of comparisons, recruit more eligible units or revisit the question. Report limited evidence when a reliable estimate is out of reach.

### Multiple comparisons and early decisions

List confirmatory comparisons and segments before launch. Account for the chosen error control in the power calculation. A Bonferroni plan divides the family significance level by the number of planned comparisons. Size each comparison for its own allocation and effect. Label additional analyses as exploratory.

For fixed-horizon tests, analyze at the planned endpoint. For sequential monitoring use a validated design with prespecified looks, stopping boundaries and interval estimates. Document any emergency stop, its reason and the limits on inference. Check the sample size and analysis against the same design.
