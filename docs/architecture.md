# System Architecture

## Analytical Pipeline

```mermaid
flowchart TD
    A[9 Raw Datasets] --> B[Data Preprocessing]
    B --> C[Data Integration]
    C --> D[Master Customer Dataset]
    D --> E[Exploratory Data Analysis]
    D --> F[Temporal Feature Engineering]
    D --> G[Customer Segmentation]
    F --> H[Experimental Churn Prediction]
    G --> I[Customer Lifetime Value]
    I --> J[Retention Recommendation]
    H -. Experimental Review Signal .-> J
    D --> J
    E --> K[SQLite Database]
    G --> K
    I --> K
    J --> K
    K --> L[Analytics Copilot]
    K --> M[FastAPI Backend]
    L --> M
    M --> N[Interactive Dashboard]
```

## Major Datasets

| Dataset | Rows | Columns |
|---|---:|---:|
| Master Customer Dataset | 8000 | 69 |
| Predictive Customer Dataset | 7273 | 41 |
| Customer Segmentation | 6009 | 77 |
| Customer Lifetime Value | 6009 | 69 |
| Retention Recommendation | 6009 | 133 |

## Technology Stack

Python, Pandas, NumPy, Scikit-learn, XGBoost,
Matplotlib, Seaborn, SQLite, FastAPI, Uvicorn,
Google Gemini, Sentence Transformers, FAISS,
HTML, CSS, JavaScript and Chart.js.

## Analytics Copilot

The Copilot supports SQL, RAG and Hybrid routing.

SQL queries are restricted to read-only operations.
RAG retrieves relevant project documentation.
Hybrid routing combines database and document evidence.

## Deployment

The dashboard communicates with a local FastAPI backend.
The system is an academic prototype and is not intended
for unauthenticated public production deployment.
