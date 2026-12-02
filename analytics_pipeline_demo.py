"""
Standalone Data Quality & Regional KPI Verification Script
Retail Sales Insights Dashboard Mini-Project
Student: Avadhut Shivaji Thakare | PRN: 2126umlm1174
Institution: Sanjivani University | Course: 26UAMES101
"""

import numpy as np
from retail_insights import generate_retail_dataset, analyze_retail_performance


def run_data_audit() -> None:
    df_run1 = generate_retail_dataset(seed=42, days_count=30)
    df_run2 = generate_retail_dataset(seed=42, days_count=30)

    # 1. Reproducibility assertion
    assert df_run1.equals(df_run2), "Seeded simulation must be deterministic."

    # 2. Vectorized calculation verification
    recomputed = np.round(
        df_run1["Daily Revenue"] / df_run1["Number of Customers"], 2
    )
    assert np.allclose(
        df_run1["Revenue per Customer"], recomputed
    ), "Vectorized division mismatch."

    # 3. Regional KPI breakdown
    stats, regional_totals = analyze_retail_performance(df_run1)
    regional_summary = (
        df_run1.groupby("Store Location")
        .agg(
            Active_Days=("Day", "count"),
            Total_Revenue=("Daily Revenue", "sum"),
            Avg_Customers=("Number of Customers", "mean"),
            Median_Spend_Per_Customer=("Revenue per Customer", "median"),
        )
        .round(2)
    )

    print("Audit Passed: Seed reproducibility & vectorized precision verified.")
    print("Overall Revenue Stats:", stats)
    print("\nDetailed Regional KPI Table:")
    print(regional_summary)
    print("\nTop Performing Region:", regional_totals.index[0])


if __name__ == "__main__":
    run_data_audit()
