# Dashboard User Guide

## Launch the Application

From the repository root:

```bash
python -m uvicorn netflix_dashboard.main:app --host 127.0.0.1 --port 8000
```

Open http://127.0.0.1:8000.

## Dashboard Pages

| Page | Purpose |
|---|---|
| Executive Overview | Business KPIs |
| Churn Analysis | Cancellation patterns |
| Customer Segmentation | Customer groups |
| Churn Prediction | Experimental model evaluation |
| Customer Lifetime Value | Estimated future revenue |
| Retention Recommendations | Priorities and strategies |
| Customer Explorer | Customer search and filtering |
| Analytics Copilot | SQL, RAG and Hybrid questions |
| Model and Data Quality | Saved validation results |

## Example Copilot Questions

- How many critical retention customers are there?
- How many customers have critical or high retention priority?
- What is the total estimated 12-month CLV?
- What are the limitations of the churn prediction model?

Local templates work without a Gemini API key.
Complex generative questions require a configured key.

## Responsible Usage

Retention recommendations are proposed actions only.

Missing viewing activity does not prove inactivity.
Missing feedback does not establish satisfaction.

CLV represents estimated discounted revenue, not profit.
The dataset currency is unspecified.

Some dashboard indicators are historical snapshots.
