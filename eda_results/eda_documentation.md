
# Exploratory Data Analysis Summary

## Project
Netflix Customer Intelligence Platform

## Objective
Understand customer behaviour, identify churn-associated
factors, evaluate customer value and identify potential
retention opportunities.

## Key Findings

1. Total customers: 8000
2. Active customers: 6009
3. Cancelled customers: 1991
4. Historical churn rate: 24.89%
5. Total successful payment amount: 1430511.33
6. Pricing and payments account for 32.60% of cancellations.
7. Repeated payment failure customers have a churn rate
   of 33.30%, compared with 20.31% for customers without
   recorded payment failures.
8. High-paying customers contribute 36.36% of total
   successful payment amounts.
9. Content-dissatisfied customers have a churn rate
   of 27.20%.
10. Low-engagement customers have a churn rate of 29.92%,
    compared with 22.31% for high-engagement customers.

## Limitations

- Historical associations do not establish causation.
- Historical aggregates may contain post-cancellation data.
- Customer subscription durations differ.
- Some engagement measurements contain inconsistencies.
- Missing feedback does not imply customer satisfaction.
- Retention candidate groups may overlap.
- Competitor-specific data is unavailable.
- Historical payment amounts do not represent future
  customer lifetime value.

## Conclusion

The EDA identified payment reliability, customer engagement,
customer value and content satisfaction as important areas
for further analysis.

These findings will guide feature engineering, customer
segmentation, churn prediction, customer lifetime value
estimation and retention recommendations.

A separate time-restricted dataset must be constructed
for predictive modelling to prevent data leakage.
