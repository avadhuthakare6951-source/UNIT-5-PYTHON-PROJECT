# 7. Testing & Debugging Report

## Test Matrix (12 Cases)

| # | Test Case Action | Test Input | Expected Result | Actual Result |
|---|---|---|---|---|
| 1 | Deterministic Seed Verification | Run `generate_retail_dataset(42, 30)` twice | Both DataFrames are 100% identical | Pass — deterministic output verified |
| 2 | Dataset Dimensions Check | `retail_df.shape` | `(30, 5)` rows and columns | Pass — 30 days across 5 fields |
| 3 | Day Index Continuity | `retail_df['Day'].tolist()` | Sequential integers `1` through `30` | Pass — continuous index verified |
| 4 | Vectorized Division Precision | Compare `Revenue per Customer` vs `round(rev / cust, 2)` | Exact element-wise match to 2 decimals | Pass — zero rounding drift |
| 5 | Regional Label Domain | `set(retail_df['Store Location'])` | Subset of `{'North', 'South', 'East', 'West'}` | Pass — valid regional tags only |
| 6 | Summary Statistics Computation | `analyze_retail_performance(retail_df)` | Returns numeric `mean_rev`, `median_rev`, `std_rev` | Pass — summary dictionary populated |
| 7 | Descending Regional Sort | `regional_totals.is_monotonic_decreasing` | `True` (highest revenue region first) | Pass — descending sort enforced |
| 8 | Zero-Customer Safety Guard | Array containing `0` in `num_customers` | Raises `ValueError` before division | Pass — division-by-zero blocked |
| 9 | Matplotlib `1x2` Figure Export | `create_foundational_dashboard(...)` | Saves `retail_foundational_charts.png` cleanly | Pass — line & bar subplots rendered |
| 10 | Seaborn Regression & Boxplot | `create_statistical_dashboard(...)` | Saves `retail_statistical_charts.png` cleanly | Pass — `regplot` & `boxplot` rendered |
| 11 | Missing Value Integrity | `retail_df.isna().sum().sum()` | `0` null or `NaN` entries | Pass — complete dataset verified |
| 12 | Standalone Audit Script | Run `python analytics_pipeline_demo.py` | Executes all assertions and prints regional KPI table | Pass — zero runtime errors |

## Sample Console Verification Output

```text
================================================================
Retail Sales Insights Dashboard: 30-Day Simulation Pipeline
================================================================
Dataset Shape: (30, 5)
Columns: ['Day', 'Store Location', 'Daily Revenue', 'Number of Customers', 'Revenue per Customer']

Audit Passed: Seed reproducibility & vectorized precision verified.
Charts saved: retail_foundational_charts.png, retail_statistical_charts.png
```

## Errors Identified & Resolved During Development
1. **Seaborn `boxplot` Cross-Version Compatibility:** Passing `palette='Set2'` without `hue='Store Location'` raises deprecation warnings in Seaborn 0.13+, while passing `legend=False` raises `TypeError` in Seaborn 0.12. Resolved by setting `hue='Store Location'`, `dodge=False`, and removing the legend handle conditionally if present.
2. **Subplot Title & Axis Label Overlap:** Wide dual-panel figures (`figsize=(15, 5)`) can clip y-axis currency labels between adjacent subplots. Resolved by calling `plt.tight_layout()` prior to saving or displaying both figures.
3. **Interactive GUI Backend Blocking in Headless Terminals:** Calling `plt.show()` in non-GUI terminals halts automated execution. Configured `matplotlib.use("Agg")` and `fig.savefig(..., dpi=150)` so charts export reliably in any environment.
