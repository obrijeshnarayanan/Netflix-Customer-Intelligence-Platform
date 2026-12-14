
# Customer Churn Prediction Documentation

## Business Objective

Identify customers who may cancel their subscriptions
within a three-month prediction horizon.

## Dataset

Historical eligible customers: 7273

Positive churn samples: 602

Negative churn samples: 6671

Historical future churn rate: 8.28%

Selected input features: 37

## Observation and Prediction Windows

Training observation: July - September 2025

Training prediction: October - December 2025

Temporal evaluation observation:
October - December 2025

Temporal evaluation prediction:
January - March 2026

Latest scoring observation:
March - May 2026

Latest scoring prediction:
June - August 2026

## Models Compared

- Dummy Classifier
- Logistic Regression
- Random Forest
- XGBoost

## Preprocessing

- Structural zero filling
- Median imputation
- Missing value indicators
- One-hot encoding
- StandardScaler
- Class imbalance weighting

## Selected Model

Model: Random Forest

Decision threshold: 0.42

Selection metric: Average Precision

Threshold selection metric: F1-score

## Historical Test Performance

Accuracy:
0.4887

Balanced Accuracy:
0.4559

Precision:
0.0691

Recall:
0.4167

F1-score:
0.1185

ROC-AUC:
0.4443

Average Precision:
0.0727

Brier Score:
0.1895

## Latest Customer Scoring

Customers scored: 6260

High-risk customers:
2774

Medium-risk customers:
3310

Low-risk customers:
176

## Limitations

- Class-weighted model scores are not calibrated probabilities.
- Missing activity records do not prove actual inactivity.
- Historical associations do not establish causation.
- Feature importance does not identify causal churn drivers.
- Risk categories are heuristic operational categories.
- Temporal evaluation can contain previously observed customers.
- Latest scoring is based on June 1, 2026.
- June-August prediction outcomes are not fully available.
- Segmentation and churn scoring snapshots differ by one month.
- Subscription transition timing and source data inconsistencies
  require additional verification before production use.
- Structural validation does not establish production readiness.

## Validation

Structural checks:
25

Passed structural checks:
25

Basic predictive quality checks passed:
False
