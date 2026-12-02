# 1. Business Problem Statement

**Project:** The "Retail Sales Insights" Dashboard (Data Science Foundations Mini-Project)  
**Student:** Avadhut Shivaji Thakare | **PRN:** 2126umlm1174  
**Institution:** Sanjivani University | **Course:** 26UAMES101

## Problem Context
A regional retail chain operating across four territories—**North**, **South**, **East**, and **West**—needs an analytical dashboard to evaluate daily store revenue, customer footfall, and per-customer spending patterns over a 30-day operating window. Without an automated data science pipeline, retail analytics workflows suffer from:
- Non-reproducible test datasets during analytics prototyping.
- Slow loop-based metric calculations across daily records.
- Fragmented regional revenue summaries across store branches.
- Limited statistical visibility into how daily customer footfall drives sales revenue.

## Core Objectives
The analytics engineering team requires a reproducible Python data pipeline (`retail_insights.ipynb` / `retail_insights.py`) that can:
1. **Simulate a repeatable 30-day retail dataset** using fixed random seeding (`np.random.seed(42)`), Normal revenue distributions (`mean = 50,000`, `std = 8,000`), and Poisson customer footfall (`lambda = 200` customers/day).
2. **Compute per-customer revenue efficiently** via C-optimized vectorized array division (`daily_revenue / num_customers`) rounded to 2 decimal places.
3. **Structure and aggregate store-level performance** in a `Pandas` DataFrame indexed across Days 1–30, computing overall mean, median, and standard deviation alongside descending regional revenue totals via `groupby()`.
4. **Visualize time-series and regional trends** using a `Matplotlib` `1x2` subplot dashboard pairing a daily revenue line chart with a regional bar comparison.
5. **Evaluate statistical relationships and regional spread** using `Seaborn` (`whitegrid` theme) via a traffic-vs-revenue linear regression plot (`regplot`) and a regional per-customer spend distribution boxplot (`boxplot`).
