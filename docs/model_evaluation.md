# Churn Model Evaluation

## Version Comparison

| Metric | Version 1 | Version 2 |
|---|---:|---:|
| Accuracy | 0.484097 | 0.463552 |
| Balanced Accuracy | 0.492417 | 0.578506 |
| Precision | 0.101355 | 0.129209 |
| Recall | 0.502924 | 0.723684 |
| F1 Score | 0.168710 | 0.219269 |
| ROC-AUC | 0.488322 | 0.604967 |
| Average Precision | 0.105039 | 0.147842 |
| Brier Score | 0.193233 | 0.092740 |

## Project Readiness Targets

| Metric | Target | Actual | Status |
|---|---:|---:|---|
| ROC-AUC | 0.65 | 0.604967 | Below target |
| Average Precision | 0.15 | 0.147842 | Below target |
| Precision | 0.20 | 0.129209 | Below target |
| Recall | 0.50 | 0.723684 | Passed |

## Validation Results

- Reproduced evaluation benchmarks: 8/8
- Basic quality checks: 7/7
- Structural validation: 22/22

## Interpretation

Version 2 improves recall, balanced accuracy,
F1 score, ROC-AUC and average precision.

Approximately 13 out of every 100 flagged customers
are actual churners in the evaluated population.

## Final Status

Experimental Improved Model.

The model should not independently trigger costly
retention interventions.

Customer value and observed behavioural concerns
remain the primary retention decision inputs.
