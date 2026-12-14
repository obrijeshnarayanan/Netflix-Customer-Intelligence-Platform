# Netflix Customer Intelligence Platform
Academic prototype; not affiliated with Netflix. Experimental churn prediction and proposed retention actions, not production decisions.

## Setup
Use Python 3.13.1 in a fresh virtual environment. The project was tested on Windows AMD64 using 13 pinned direct dependencies. These pins do not constitute a complete transitive dependency lockfile. From repository root run `python -m pip install -r requirements.txt`.

## Option A: Rebuild from raw data
Place the nine authorized CSVs in `data/raw/` using the filenames below. Launch `python -m jupyterlab` from the repository root, open Netflix.ipynb and run in order. The original analytical pipeline was successfully executed from a fresh kernel using the authorized datasets in the tested local environment. The notebook contains 571 original cells and its analytical source has been preserved. Independent clean-directory reproduction remains unverified.

## Option B: Serve existing results
Copy the 18 generated CSVs to the exact paths below. Run `python build_database.py`. No training or raw data needed for this option. A previously built compatible SQLite database can also be placed in `generative_ai_copilot/` instead. Rebuild explicitly when CSVs change.

## Launch
Optional: set GEMINI_API_KEY in your shell environment (PowerShell: `$env:GEMINI_API_KEY = Read-Host "Gemini key"`). The .env.example is documentation only; no automatic .env loading. Never commit a real key.
Run `python -m uvicorn netflix_dashboard.main:app --host 127.0.0.1 --port 8000` from repository root. Open http://127.0.0.1:8000 and /docs. Local templates work without Gemini. Complex queries need a key; semantic retrieval may download a model. GitHub Pages cannot execute FastAPI; GitHub stores the code, the server runs locally or on a Python host. Do not expose this unauthenticated prototype publicly.

## Dataset checklist
Raw inputs (9):
- `data/raw/customers.csv`
- `data/raw/subscription_plans.csv`
- `data/raw/subscriptions.csv`
- `data/raw/payments.csv`
- `data/raw/content.csv`
- `data/raw/viewing_activity.csv`
- `data/raw/customer_feedback.csv`
- `data/raw/support_tickets.csv`
- `data/raw/churn_labels.csv`

Generated inputs (18):
- `master_data/master_customer_dataset.csv` → `customer_analytics`
- `customer_segmentation/segmented_customers.csv` → `customer_segments`
- `customer_segmentation/cluster_profile.csv` → `segment_profiles`
- `customer_lifetime_value/customer_clv_dataset.csv` → `customer_clv`
- `retention_recommendation/retention_customer_dataset.csv` → `customer_retention`
- `retention_recommendation/customer_action_plan.csv` → `customer_actions`
- `eda_results/business_kpis.csv` → `business_kpis`
- `eda_results/business_insights.csv` → `business_insights`
- `eda_results/cancellation_analysis.csv` → `cancellation_analysis`
- `eda_results/payment_failure_analysis.csv` → `payment_failure_analysis`
- `eda_results/engagement_churn_analysis.csv` → `engagement_churn_analysis`
- `retention_recommendation/customer_problem_report.csv` → `customer_problems`
- `retention_recommendation/retention_strategy_summary.csv` → `retention_strategies`
- `retention_recommendation/retention_priority_summary.csv` → `retention_priorities`
- `retention_recommendation/department_workload.csv` → `department_workload`
- `retention_recommendation/retention_scenario_analysis.csv` → `retention_scenarios`
- `retention_recommendation/retention_business_kpis.csv` → `retention_kpis`
- `retention_recommendation/retention_coverage_report.csv` → `retention_coverage`

## Optional artifacts
Keep `current_predictions_v2.csv`, `fresh_temporal_report.csv`, `version_comparison_report.csv`, `quality_report_v2.csv`, `clv_validation_report.csv`, `retention_validation_report.csv`, and model/segmentation reports for evidence. Cleaned, integrated and intermediate CSVs are regenerated, not needed to serve the dashboard. Saved model binaries are not used by the current serving API. Knowledge index and metadata can be regenerated. The Copilot optionally reads the phase documentation and retention configuration JSON files. Some dashboard charts are historical snapshots, not live model inference.

## Publication safety
No datasets are bundled. CSVs, databases and model binaries are ignored by default. Review licensing, identifiers, free text and personal data before publishing any dataset. Removing named columns is not anonymization. Never commit private data or secrets; use authorized synthetic or anonymized data. Notebook outputs were cleared. The existing validation tests expect the original dataset's reported totals. End-to-end analytical execution and application smoke testing were successfully completed in the tested local environment using the authorized datasets. Reproduction requires access to compatible datasets. Cross-platform compatibility and production readiness remain unverified.


## Project Documentation

- [System Architecture](docs/architecture.md)
- [Model Evaluation](docs/model_evaluation.md)
- [Validation Report](docs/validation_report.md)
- [Dashboard User Guide](docs/user_guide.md)


## Verified Project Results

| Indicator | Result |
|---|---:|
| Historical customers | 8,000 |
| Active customers | 6,009 |
| Cancelled customers | 1,991 |
| Historical churn proportion | 24.8875% |
| Customer segments | 2 |
| Estimated 12-month CLV | 312,493.18 |
| Critical retention customers | 91 |
| High-priority retention customers | 941 |
| Critical or high-priority customers | 1,032 |
| SQLite analytical tables | 18 |
| Analytical benchmark checks | 14/14 |
| Churn evaluation benchmarks | 8/8 |
| Churn quality checks | 7/7 |
| Churn structural checks | 22/22 |
| Final application smoke checks | 7/7 |

The dataset currency is unspecified.

The churn prediction model remains experimental.
Retention recommendations are proposed actions only.
CLV represents estimated discounted revenue, not profit.

These validation results describe the tested environment
and do not establish production readiness.
