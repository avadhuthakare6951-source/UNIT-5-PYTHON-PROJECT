# 4. Flowchart Representation

Terminals use `[ START / END ]`, decision points use `< Decision? >`, and processing steps appear in plain text.

## 4.1 Synthetic Data Generation & Validation Pipeline

```text
[ START ]
    |
    v
Initialize np.random.seed(42) and days_count = 30
    |
    v
Generate daily_revenue ~ Normal(50000, 8000) & round(2)
    |
    v
Generate num_customers ~ Poisson(lam=200)
    |
    v
< Any value in num_customers <= 0 ? >
    |-- Yes --> Raise ValueError("Customer traffic must contain strictly positive counts.") --> [ END ]
    |
    |-- No  --> Compute revenue_per_customer = round(daily_revenue / num_customers, 2)
    v
Sample 30 Store Locations from ['North', 'South', 'East', 'West']
    |
    v
Assemble 30-row Pandas DataFrame (df)
    |
    v
[ END ]
```

## 4.2 Aggregation & Dual-Dashboard Visualization Dispatch

```text
[ START ]
    |
    v
Compute Daily Revenue mean, median, and standard deviation
    |
    v
Group df by 'Store Location', sum 'Daily Revenue', sort descending
    |
    v
Create Matplotlib 1x2 Subplots (figsize=(15, 5))
    |-- axes[0]: Daily Revenue Line Trend (markers + dashed grid)
    |-- axes[1]: Regional Total Revenue Bar Chart
    v
Apply plt.tight_layout() and export retail_foundational_charts.png
    |
    v
Set Seaborn theme ("whitegrid") & create 1x2 Subplots (figsize=(15, 5))
    |-- axes[0]: sns.regplot (Customers vs Daily Revenue)
    |-- axes[1]: sns.boxplot (Store Location vs Revenue per Customer)
    v
Apply plt.tight_layout() and export retail_statistical_charts.png
    |
    v
[ END ]
```
