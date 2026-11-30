# ==============================================================================
# DATA SCIENCE FOUNDATIONS MINI-PROJECT: The "Retail Sales Insights" Dashboard
# Synthetic Retail Dataset Simulation, Aggregation, and Statistical Visualization
# ==============================================================================

# ------------------------------------------------------------------------------
# Step 1: Data Generation (NumPy)
# ------------------------------------------------------------------------------
import numpy as np

# Set random seed for reproducibility
np.random.seed(42)

# Generate synthetic data for 30 days
days_count = 30

# Normal distribution: mean = 50,000, std = 8,000
daily_revenue = np.round(np.random.normal(loc=50000, scale=8000, size=days_count), 2)

# Poisson distribution: lambda (mean customers/day) = 200
num_customers = np.random.poisson(lam=200, size=days_count)

# Vectorized array-to-array division for Revenue per Customer
revenue_per_customer = np.round(daily_revenue / num_customers, 2)

# Quick verification of generated arrays
print("Sample Daily Revenue (first 5 days):", daily_revenue[:5])
print("Sample Customers (first 5 days):", num_customers[:5])
print("Sample Revenue/Customer (first 5 days):", revenue_per_customer[:5])


# ------------------------------------------------------------------------------
# Step 2: Data Structuring & Analysis (Pandas)
# ------------------------------------------------------------------------------
import pandas as pd

# Create Day column (1 through 30) and randomly assign Store Locations
days = np.arange(1, 31)
locations = np.random.choice(['North', 'South', 'East', 'West'], size=days_count)

# Construct the DataFrame
df = pd.DataFrame({
    'Day': days,
    'Store Location': locations,
    'Daily Revenue': daily_revenue,
    'Number of Customers': num_customers,
    'Revenue per Customer': revenue_per_customer
})

# Display the first 10 rows
print("\n--- First 10 Rows of Retail Dataset ---")
print(df.head(10))

# Calculate summary statistics for Daily Revenue
mean_rev = df['Daily Revenue'].mean()
median_rev = df['Daily Revenue'].median()
std_rev = df['Daily Revenue'].std()

print("\n--- Daily Revenue Summary Statistics ---")
print(f"Mean Daily Revenue:   ₹{mean_rev:,.2f}")
print(f"Median Daily Revenue: ₹{median_rev:,.2f}")
print(f"Standard Deviation:   ₹{std_rev:,.2f}\n")

# Group by Store Location to calculate total revenue
location_revenue = df.groupby('Store Location')['Daily Revenue'].sum().sort_values(ascending=False)
print("--- Total Revenue by Store Location ---")
print(location_revenue)


# ------------------------------------------------------------------------------
# Step 3: Foundational Visualization (Matplotlib)
# ------------------------------------------------------------------------------
import matplotlib.pyplot as plt

# Initialize a figure with 1 row and 2 columns
fig, axes = plt.subplots(1, 2, figsize=(15, 5))

# Subplot 1: Line chart of Daily Revenue over 30 days
axes[0].plot(df['Day'], df['Daily Revenue'], marker='o', linestyle='-',
             color='#1f77b4', linewidth=2)
axes[0].set_title('Daily Revenue Trend (30-Day Period)', fontsize=13, fontweight='bold')
axes[0].set_xlabel('Day', fontsize=11)
axes[0].set_ylabel('Daily Revenue (₹)', fontsize=11)
axes[0].grid(True, linestyle='-', alpha=0.6)

# Subplot 2: Bar chart of Total Revenue per Store Location
colors = ['#2ca02c', '#ff7f0e', '#9467bd', '#d62728']
axes[1].bar(location_revenue.index, location_revenue.values, color=colors,
            edgecolor='black', alpha=0.85)
axes[1].set_title('Total Revenue by Store Location', fontsize=13, fontweight='bold')
axes[1].set_xlabel('Store Location', fontsize=11)
axes[1].set_ylabel('Total Revenue (₹)', fontsize=11)
axes[1].grid(axis='y', linestyle='--', alpha=0.6)

# Adjust layout to prevent overlapping labels
plt.tight_layout()
plt.show()


# ------------------------------------------------------------------------------
# Step 4: Statistical Visualization (Seaborn)
# ------------------------------------------------------------------------------
import seaborn as sns

# Set Seaborn visual theme
sns.set_theme(style="whitegrid")

# Initialize side-by-side figure for statistical plots
fig, axes = plt.subplots(1, 2, figsize=(15, 5))

# Plot 1: Scatter plot with linear regression line
sns.regplot(
    data=df,
    x='Number of Customers',
    y='Daily Revenue',
    ax=axes[0],
    scatter_kws={'alpha': 0.75, 'color': '#005b96'},
    line_kws={'color': '#d9534f', 'label': 'Linear Fit'}
)
axes[0].set_title('Number of Customers vs. Daily Revenue', fontsize=13, fontweight='bold')
axes[0].set_xlabel('Number of Customers', fontsize=11)
axes[0].set_ylabel('Daily Revenue (₹)', fontsize=11)
axes[0].legend()

# Plot 2: Boxplot of Revenue per Customer by Store Location
sns.boxplot(
    data=df,
    x='Store Location',
    y='Revenue per Customer',
    hue='Store Location',
    palette='Set2',
    legend=False,
    ax=axes[1]
)
axes[1].set_title('Revenue per Customer Distribution by Location', fontsize=13, fontweight='bold')
axes[1].set_xlabel('Store Location', fontsize=11)
axes[1].set_ylabel('Revenue per Customer (₹)', fontsize=11)

plt.tight_layout()
plt.show()
