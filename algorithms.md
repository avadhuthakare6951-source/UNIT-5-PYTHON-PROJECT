# 3. Algorithm Design

## 3.1 Synthetic Retail Dataset Generation (`generate_retail_dataset`)
1. Start.
2. Set random seed using `np.random.seed(42)` and set `days_count = 30`.
3. Sample `daily_revenue` from `np.random.normal(loc=50000, scale=8000, size=days_count)` and round to 2 decimal places using `np.round(..., 2)`.
4. Sample `num_customers` from `np.random.poisson(lam=200, size=days_count)`.
5. Validate that no element in `num_customers` is `<= 0` to prevent division-by-zero errors.
6. Compute `revenue_per_customer = np.round(daily_revenue / num_customers, 2)` via vectorized division.
7. Sample 30 regional labels from `['North', 'South', 'East', 'West']` via `np.random.choice(..., size=days_count)`.
8. Construct and return the 30-row `Pandas` DataFrame.
9. Stop.

## 3.2 DataFrame Analysis & Regional Aggregation (`analyze_retail_performance`)
1. Start.
2. Accept the 30-row `df` containing `Daily Revenue` and `Store Location`.
3. Compute overall `mean_rev`, `median_rev`, and `std_rev` on `df['Daily Revenue']`.
4. Compute `location_revenue = df.groupby('Store Location')['Daily Revenue'].sum().sort_values(ascending=False)`.
5. Return the summary statistics dictionary and `location_revenue` Series.
6. Stop.

## 3.3 Dual-Panel Visualization Pipeline (`create_foundational_dashboard` & `create_statistical_dashboard`)
1. Start.
2. Initialize `Matplotlib` figure with `plt.subplots(1, 2, figsize=(15, 5))`.
3. Plot `Day` vs `Daily Revenue` on `axes[0]` with `marker='o'`, `color='#1f77b4'`, `linewidth=2`, bold title, and dashed gridlines.
4. Plot `location_revenue` bar chart on `axes[1]` using colors `['#2ca02c', '#ff7f0e', '#9467bd', '#d62728']` and `edgecolor='black'`.
5. Apply `plt.tight_layout()` and export the foundational figure.
6. Apply `sns.set_theme(style="whitegrid")` and create a second `(15, 5)` `1x2` subplot canvas.
7. Render `sns.regplot` (`Number of Customers` vs `Daily Revenue`) on `axes[0]` and `sns.boxplot` (`Store Location` vs `Revenue per Customer`, `hue='Store Location'`, `palette='Set2'`, `dodge=False`) on `axes[1]`.
8. Apply `plt.tight_layout()` and export the statistical figure.
9. Stop.
