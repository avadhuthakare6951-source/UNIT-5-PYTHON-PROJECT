# 2. Software Requirement Specification (SRS)

## 2.1 Functional Requirements
1. **Reproducible Synthetic Simulation (`NumPy`):** The system shall initialize `np.random.seed(42)` and generate 30 daily revenue figures from a Normal distribution (`loc=50000`, `scale=8000`) and 30 customer counts from a Poisson distribution (`lam=200`).
2. **Vectorized Metric Computation:** The system shall calculate `Revenue per Customer` using element-wise array division rounded to 2 decimal places via `np.round()` without explicit Python loops.
3. **Structured DataFrame & Regional Tagging (`Pandas`):** The system shall assemble a 30-row DataFrame containing `Day` (`1` to `30`), `Store Location` randomly sampled from `['North', 'South', 'East', 'West']`, `Daily Revenue`, `Number of Customers`, and `Revenue per Customer`.
4. **Statistical Summary & Regional Grouping:** The system shall compute overall `mean`, `median`, and `std` for `Daily Revenue`, and aggregate total revenue per `Store Location` sorted in descending order.
5. **Foundational Dual-Panel Visualization (`Matplotlib`):** The system shall render a `(15, 5)` figure with `1x2` subplots displaying a daily revenue line trend with circular markers and dashed gridlines alongside a color-coded regional revenue bar chart.
6. **Statistical Regression & Distribution Graphics (`Seaborn`):** The system shall apply `sns.set_theme(style="whitegrid")` and render a `(15, 5)` `1x2` figure containing a linear regression scatter plot (`sns.regplot`) and a regional quartile boxplot (`sns.boxplot` with `palette='Set2'`).

## 2.2 Non-Functional Requirements
- **Reproducibility:** Fixed seeding guarantees identical synthetic datasets, summary metrics, and visual outputs across repeated runs.
- **Computational Efficiency:** Vectorized `NumPy` operations and `Pandas` column operations execute in milliseconds with zero Python `for`-loop overhead.
- **Visual Readability:** Bold titles, clear axis labels, high-contrast palettes, black bar edges, and `plt.tight_layout()` prevent label overlap.
- **Modularity & Maintainability:** Simulation, aggregation, visualization, and verification checks are separated into clean, reusable functions.
