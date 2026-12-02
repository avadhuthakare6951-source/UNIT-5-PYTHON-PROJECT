"""
The "Retail Sales Insights" Dashboard
Synthetic Retail Dataset Simulation, Aggregation, and Statistical Visualization
Using NumPy, Pandas, Matplotlib, and Seaborn
Student: Avadhut Shivaji Thakare | PRN: 2126umlm1174
Institution: Sanjivani University | Course: 26UAMES101
"""

import matplotlib
matplotlib.use("Agg")  # Enables headless rendering across CLI and CI environments

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# ==============================================================================
# STEP 1: NUMPY — SYNTHETIC DATA GENERATION
# ==============================================================================
def generate_retail_dataset(seed: int = 42, days_count: int = 30) -> pd.DataFrame:
    """Simulates a 30-day synthetic retail dataset using NumPy distributions."""
    np.random.seed(seed)

    # Normal distribution: mean = 50,000, std = 8,000
    daily_revenue = np.round(
        np.random.normal(loc=50000, scale=8000, size=days_count), 2
    )

    # Poisson distribution: lambda = 200 customers/day
    num_customers = np.random.poisson(lam=200, size=days_count)
    if np.any(num_customers <= 0):
        raise ValueError("Customer traffic must contain strictly positive counts.")

    # Vectorized division for Revenue per Customer
    revenue_per_customer = np.round(daily_revenue / num_customers, 2)

    # Regional store assignment
    locations = np.random.choice(
        ["North", "South", "East", "West"], size=days_count
    )

    df = pd.DataFrame(
        {
            "Day": np.arange(1, days_count + 1),
            "Store Location": locations,
            "Daily Revenue": daily_revenue,
            "Number of Customers": num_customers,
            "Revenue per Customer": revenue_per_customer,
        }
    )
    return df


# ==============================================================================
# STEP 2: PANDAS — STRUCTURING & REGIONAL AGGREGATION
# ==============================================================================
def analyze_retail_performance(df: pd.DataFrame) -> tuple[dict, pd.Series]:
    """Computes summary statistics and descending regional revenue totals."""
    summary_stats = {
        "mean_rev": round(float(df["Daily Revenue"].mean()), 2),
        "median_rev": round(float(df["Daily Revenue"].median()), 2),
        "std_rev": round(float(df["Daily Revenue"].std()), 2),
    }

    location_revenue = (
        df.groupby("Store Location")["Daily Revenue"]
        .sum()
        .sort_values(ascending=False)
    )
    return summary_stats, location_revenue


# ==============================================================================
# STEP 3: MATPLOTLIB — FOUNDATIONAL VISUALIZATION (1x2 SUBPLOTS)
# ==============================================================================
def create_foundational_dashboard(
    df: pd.DataFrame,
    location_revenue: pd.Series,
    output_path: str = "retail_foundational_charts.png",
) -> None:
    """Renders daily revenue line trend and regional total revenue bar chart."""
    fig, axes = plt.subplots(1, 2, figsize=(15, 5))

    # Subplot 1: Line chart of Daily Revenue
    axes[0].plot(
        df["Day"],
        df["Daily Revenue"],
        marker="o",
        color="#1f77b4",
        linewidth=2,
    )
    axes[0].set_title("Daily Revenue Trend (30-Day Period)", fontweight="bold")
    axes[0].set_xlabel("Day")
    axes[0].set_ylabel("Daily Revenue (INR)")
    axes[0].grid(True, linestyle="--", alpha=0.6)

    # Subplot 2: Bar chart of Total Revenue per Store Location
    colors = ["#2ca02c", "#ff7f0e", "#9467bd", "#d62728"]
    axes[1].bar(
        location_revenue.index,
        location_revenue.values,
        color=colors[: len(location_revenue)],
        edgecolor="black",
    )
    axes[1].set_title("Total Revenue by Store Location", fontweight="bold")
    axes[1].set_xlabel("Store Location")
    axes[1].set_ylabel("Total Revenue (INR)")
    axes[1].grid(axis="y", linestyle="--", alpha=0.5)

    plt.tight_layout()
    fig.savefig(output_path, dpi=150)
    plt.close(fig)


# ==============================================================================
# STEP 4: SEABORN — STATISTICAL GRAPHICS (WHITEGRID THEME)
# ==============================================================================
def create_statistical_dashboard(
    df: pd.DataFrame,
    output_path: str = "retail_statistical_charts.png",
) -> None:
    """Renders linear regression scatter plot and regional spend boxplot."""
    sns.set_theme(style="whitegrid")
    fig, axes = plt.subplots(1, 2, figsize=(15, 5))

    # Plot 1: Scatter plot with fitted linear regression line
    sns.regplot(
        data=df,
        x="Number of Customers",
        y="Daily Revenue",
        ax=axes[0],
        scatter_kws={"color": "#005b96"},
        line_kws={"color": "#d9534f"},
    )
    axes[0].set_title("Customer Traffic vs. Daily Revenue Fit", fontweight="bold")

    # Plot 2: Boxplot of Revenue per Customer by Store Location
    sns.boxplot(
        data=df,
        x="Store Location",
        y="Revenue per Customer",
        hue="Store Location",
        palette="Set2",
        dodge=False,
        ax=axes[1],
    )
    if axes[1].get_legend() is not None:
        axes[1].get_legend().remove()
    axes[1].set_title("Revenue per Customer Distribution by Region", fontweight="bold")

    plt.tight_layout()
    fig.savefig(output_path, dpi=150)
    plt.close(fig)


# ==============================================================================
# EXECUTION DRIVER
# ==============================================================================
if __name__ == "__main__":
    print("=" * 64)
    print("Retail Sales Insights Dashboard: 30-Day Simulation Pipeline")
    print("=" * 64)

    retail_df = generate_retail_dataset(seed=42, days_count=30)
    stats, regional_totals = analyze_retail_performance(retail_df)

    print(f"Dataset Shape: {retail_df.shape}")
    print(f"Columns: {list(retail_df.columns)}")
    print(f"Summary Metrics: {stats}")
    print("\nRegional Revenue Ranking (Descending):")
    print(regional_totals.round(2))

    create_foundational_dashboard(retail_df, regional_totals)
    create_statistical_dashboard(retail_df)
    print("\nCharts saved: retail_foundational_charts.png, retail_statistical_charts.png")
