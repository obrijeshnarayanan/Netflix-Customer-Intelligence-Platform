
# Personalised Retention Recommendation System

## Objective

Generate explainable customer retention recommendations
using customer segmentation, estimated customer lifetime
value and recent observed customer behaviour.

## Customer Population

Active customers: 6009

## Reference Date

2026-07-01

## Methodology

- Recent payment behaviour analysis
- Recent viewing behaviour analysis
- Customer feedback analysis
- Customer support analysis
- Behavioural concern scoring
- Customer value integration
- Rule-based retention prioritisation
- Personalised recommendation generation
- Department assignment
- Customer action queue
- Illustrative retention scenario analysis

## Results

Critical customers:
91

Critical and high priority customers:
1032

High-value high-concern customers:
149

Manual review customers:
2274

Total estimated 12-month CLV:
312493.18

CLV associated with observed concerns:
102648.19

## Validation

Structural checks passed:
30/30

Overall validation:
True

## Limitations

- Retention recommendations are rule-based.
- Concern scores are not churn probabilities.
- Rule weights and thresholds are heuristic.
- Missing activity records do not prove inactivity.
- Payments have a one-month observation lag.
- Feedback keyword matching can misclassify concerns.
- Support status is treated as available at the reference date.
- Some problem indicators overlap.
- CLV is a scenario-based revenue estimate, not profit.
- Experimental churn scores are used for manual review only.
- The churn scoring date differs from the CLV reference date.
- Campaign effectiveness has not been independently measured.
- Revenue recovery scenarios are hypothetical.
- Campaign costs and contribution margins are unavailable.
- Recommendations have not been executed.
- Controlled experiments are required to estimate retention lift.
