
# Enhanced Behavioural Churn Prediction - Version 2

## Objective

Improve customer churn prediction by incorporating
historical behaviour, recent activity and behavioural trends.

## Improvements

- Historical data quality audit
- Lifetime payment history
- Multiple payment observation windows
- Recent viewing behaviour
- Viewing engagement changes
- Historical subscription transition reconstruction
- Long-term customer feedback
- Long-term customer support history
- Multiple historical snapshots
- Customer-grouped dataset splitting
- Weighted and unweighted model comparison
- Grouped hyperparameter optimisation
- Probability calibration attempt
- Later-period temporal evaluation

## Dataset

Development observations:
21524

Unique development customers:
7463

Selected features:
105

Development snapshots:
['2025-10-01', '2025-11-01', '2025-12-01']

## Selected Model

Model: Random Forest

Version: Tuned

Threshold: 0.078530

Calibration selected: True

## Fresh Temporal Evaluation

Observation cutoff: April 1, 2026

Prediction period: April - June 2026

Customers: 6571

ROC-AUC: 0.6050

Average Precision:
0.1478

Precision: 0.1292

Recall: 0.7237

F1-score: 0.2193

Brier score:
0.0927

## Final Status

Experimental Improved Model

Structural validation:
22/22

Basic predictive quality passed:
True

Proposed MVP quality passed:
False

## Limitations

- Multiple snapshots contain repeated customers.
- Historical development outcome windows overlap.
- Temporal evaluation can contain previously observed customers.
- Model selection and tuning use historical development data.
- Feature selection is performed before internal tuning folds.
- Existing Version 1 aggregate features are partially retained.
- Source data inconsistencies may remain.
- Missing records do not establish actual customer inactivity.
- Catalogue prices are not verified historical prices.
- Calibration does not guarantee accurate probabilities.
- Risk categories are heuristic.
- Scoring and segmentation dates differ by one month.
- The latest prediction horizon is June - August 2026.
- Production readiness requires further independent validation.
- If predictive quality is insufficient, risk scores should
  remain experimental and rule-based retention should be used.
