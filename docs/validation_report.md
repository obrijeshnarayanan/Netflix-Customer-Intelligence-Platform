# Final Project Validation Report

## Tested Environment

- Date: 14 December 2026
- Python 3.13.1
- Windows AMD64
- 13 pinned direct dependencies
- Dependency compatibility check passed

## Notebook Reproducibility

| Category | Passed | Total |
|---|---:|---:|
| Analytical benchmarks | 14 | 14 |
| Churn evaluation benchmarks | 8 | 8 |
| Churn quality checks | 7 | 7 |
| Churn structural checks | 22 | 22 |
| Combined checks | 51 | 51 |

These counts do not represent prediction accuracy
or independent statistical evidence.

## Database Validation

- Analytical tables: 18/18
- Earlier SQLite integrity check: OK
- Final database reconstruction: Successful
- Final build warnings: None reported

## Final Application Smoke Test

| Verification | Result |
|---|---|
| Database reconstruction | Passed |
| Backend health | Passed |
| Gemini key configuration detected | Passed |
| Dashboard connectivity | Passed |
| Local SQL execution | Passed |
| Local SQL numerical accuracy | Passed |
| Final KPI verification | Passed |

## Verified API Results

| KPI | Actual |
|---|---:|
| Historical customers | 8000 |
| Active customers | 6009 |
| Cancelled customers | 1991 |
| Critical customers | 91 |
| Estimated 12-month CLV | 312493.18 |
| Currency | Unspecified |

## Copilot Smoke Test

Question: How many customers have critical or high
retention priority?

- Expected: 1032
- Actual: 1032
- Route: SQL
- Mode: local_sql
- Response time: 0.04 seconds
- Result: Passed

## Earlier Application Testing

- GET endpoint tests: 11/11
- KPI checks: 5/5
- Local Copilot tests: 6/6
- Combined integration checks: 22/22
- Dashboard pages visually inspected: 9/9
- Generative SQL, RAG and Hybrid demonstrated

## Dataset Documentation

- Raw datasets: 9
- Documented datasets: 14
- Documented column entries: 464

## Limitations

Clean-directory reproduction, cross-platform
compatibility, broader generative answer accuracy
and production security remain unverified.

Churn prediction remains experimental.
