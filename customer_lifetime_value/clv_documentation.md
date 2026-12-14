
# Customer Lifetime Value Analysis

## Project

Netflix Customer Intelligence Platform

## Objective

Estimate the future revenue potential of active customers
and identify valuable customers requiring retention attention.

## Customer Population

Active customers: 6009

Reference date: 2026-06-30

Forecast horizon: 12 months

## Methodology

Monthly revenue proxy:

Historical successful payment amount divided by elapsed
customer tenure in months.

A minimum tenure of one month is applied.

Monthly revenue is capped at the 99th percentile.

Primary CLV:

Discounted expected revenue over 12 months using a
population-level historical churn probability.

Experimental personalised CLV:

Discounted expected revenue using individual Version 2
churn model scores.

Missing individual churn scores use the population baseline.

## Assumptions

Annual discount rate: 10.00%

Historical 90-day churn probability:
10.4094%

Equivalent monthly churn probability:
3.5977%

Monthly revenue cap: 22.4124

Monthly revenue is assumed constant over the forecast period.

Monthly churn hazard is assumed constant.

Revenue is recognised at the end of each surviving month.

## Results

Total historical revenue:
1096145.8700

Average estimated monthly revenue:
5.7224

Total estimated 12-month CLV:
312493.1802

Average estimated 12-month CLV:
52.0042

Median estimated 12-month CLV:
37.9488

Total baseline revenue at risk:
79522.9617

Total experimental revenue at risk:
69019.9595

High-value high-concern customers:
147

Critical retention customers:
56

## Validation

Structural checks passed:
34/34

Overall validation:
True

## Limitations

- This is a finite-horizon revenue proxy, not exact lifetime profit.
- Customer acquisition costs and profit margins are unavailable.
- Dataset currency and currency consistency are unverified.
- Historical payments may be incomplete.
- Historical revenue divided by elapsed tenure may underestimate
  or overestimate actual monthly recurring revenue.
- Customer tenure does not establish continuous paid subscription.
- Payment records end on May 31, 2026.
- Customer segmentation uses June 30, 2026 data.
- Individual churn predictions use June 1, 2026 data.
- Personalised churn scores are experimental.
- Individual scores are not verified future churn probabilities.
- Historical population churn may not remain constant.
- The primary CLV uses a common population churn baseline,
  so its customer ranking is driven by estimated monthly revenue.
- The discount rate is an assumed analytical parameter.
- Revenue capping may underestimate legitimate high-value customers.
- Sensitivity scenarios are assumptions, not confidence intervals.
- Customer value thresholds are population-relative.
- Percentile ties can produce unequal category sizes.
- Rule-based risk weights are heuristic and not trained.
- Missing feedback does not indicate customer satisfaction.
- Recorded viewing absence does not establish actual inactivity.
- Historical risk indicators are not necessarily current.
- Revenue at risk is a modelled revenue shortfall, not guaranteed loss.
- Retention priority is a preliminary screening mechanism.
- Future revenue outcomes are unavailable for forecast validation.
- No causal retention effectiveness has been established.
- Structural validation does not establish predictive CLV accuracy.
