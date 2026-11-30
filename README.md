# UNIT-5-PYTHON-PROJECT
The Retail Sales Insights Dashboard is a Python data science project that simulates 30 days of retail data and analyzes revenue, customers, and regional performance using NumPy and Pandas. It applies statistical calculations and visualizations with Matplotlib and Seaborn to identify sales trends, compare regions etc
Retail Sales Insights Dashboard
Overview:
The Retail Sales Insights Dashboard is an end-to-end Python data science mini-project (retail_insights.ipynb) that simulates, analyzes, and visualizes a synthetic 30-day retail performance dataset across four store regions (North, South, East, and West).
Key Highlights & Workflow:
Reproducible Simulation (NumPy): Generates 30 days of synthetic revenue (Normal distribution) and customer footfall (Poisson distribution) using a fixed random seed (seed(42)), paired with vectorized array division to compute Revenue per Customer.
Data Structuring & Aggregation (Pandas): Organizes metrics into a clean tabular DataFrame, calculates summary statistics (mean, median, standard deviation), and performs regional groupby() revenue rankings.
Foundational Visualization (Matplotlib): Builds a dual-panel (1×2) layout comparing daily revenue trends over time alongside total revenue across store locations.
Statistical Graphics (Seaborn): Applies whitegrid styling to model customer-to-revenue correlation via linear regression (regplot) and compare regional spend distributions via categorical boxplots (boxplot).
