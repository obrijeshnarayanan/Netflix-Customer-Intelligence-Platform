
# Customer Segmentation Documentation

## Objective

Segment active customers based on revenue contribution,
utilisation and subscription tenure.

## Dataset

Source: master_customer

Total customers: 8000

Active customers: 6009

Reference date: 30 June 2026

## Methodology

Algorithm: K-Means Clustering

Original features: 10

Selected features: 8

Missing value treatment: Structural zeros and median imputation

Outlier treatment: Selected continuous features capped at
the 1st and 99th percentiles

Correlation threshold: 0.90

Feature scaling: StandardScaler

Cluster selection: Highest silhouette score among models
meeting the minimum cluster size criterion, where possible

Selected number of clusters: 2

## Evaluation

Silhouette Score:
0.2429

Davies-Bouldin Index:
1.8254

Calinski-Harabasz Score:
1144.4190

## Business Applications

- Customer profiling
- Personalised engagement strategies
- Revenue protection
- Customer retention campaigns
- Customer value analysis

## Limitations

- Historical spending does not represent future customer lifetime value.
- Monthly revenue proxy is an approximation, not actual recurring revenue.
- Tenure does not necessarily indicate continuous subscription or loyalty.
- Cluster names are based on heuristic business rules.
- Missing activity records may not indicate actual inactivity.
- Customer segments do not represent predicted churn risk.
- K-Means is sensitive to feature selection and scaling.
- Full-period segmentation must not be used as an input to the
  historical churn prediction model.

## Validation

Total checks: 19

Passed checks: 19

Overall validation: True
