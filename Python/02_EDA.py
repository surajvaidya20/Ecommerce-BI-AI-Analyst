
# =====================================================
# PROJECT: E-commerce Business Intelligence & AI Analyst
# PURPOSE: Exploratory Data Analysis (EDA)
# =====================================================

from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import StrMethodFormatter


# =====================================================
# 1. PROJECT PATH CONFIGURATION
# =====================================================

PROJECT_DIR = Path(__file__).resolve().parent.parent

DATASET_PATH = (
    PROJECT_DIR
    / "Dataset"
    / "Clean_Sales_Performance_Dataset_Validated.csv"
)


# =====================================================
# 2. LOAD VALIDATED DATASET
# =====================================================

if not DATASET_PATH.exists():
    raise FileNotFoundError(
        f"Validated dataset not found: {DATASET_PATH}"
    )

df = pd.read_csv(DATASET_PATH)

# Standardize column names for consistent analysis
df.columns = df.columns.str.strip().str.lower()

required_columns = {
    "order_id",
    "order_date",
    "customer_id",
    "region",
    "category",
    "product",
    "sales",
    "profit",
    "discount",
    "salesperson"
}

missing_columns = required_columns - set(df.columns)

if missing_columns:
    raise ValueError(
        f"Missing required columns: {sorted(missing_columns)}"
    )

df["order_date"] = pd.to_datetime(
    df["order_date"],
    errors="raise"
)

print("=" * 60)
print("EXPLORATORY DATA ANALYSIS")
print("=" * 60)

print("\nValidated dataset loaded successfully.")

print(f"Total rows: {len(df):,}")
print(f"Total columns: {len(df.columns)}")

print("\nDataset preview:")
print(df.head().to_string(index=False))

print("\nDate range:")
print(f"Start date: {df['order_date'].min().date()}")
print(f"End date: {df['order_date'].max().date()}")


# =====================================================
# 3. BUSINESS KPI SUMMARY
# =====================================================

total_sales = df["sales"].sum()
total_profit = df["profit"].sum()
total_orders = df["order_id"].nunique()

profit_margin = (
    total_profit / total_sales * 100
    if total_sales != 0
    else 0
)

print("\n" + "=" * 60)
print("BUSINESS KPI SUMMARY")
print("=" * 60)

print(f"Total Sales   : {total_sales:,.2f}")
print(f"Total Profit  : {total_profit:,.2f}")
print(f"Total Orders  : {total_orders:,}")
print(f"Profit Margin : {profit_margin:.2f}%")


# =====================================================
# 4. CHART CONFIGURATION
# =====================================================

plt.style.use("default")


def print_section(number, title):

    print("\n" + "=" * 60)
    print(f"QUESTION {number}: {title}")
    print("=" * 60)


def show_bar_chart(
    data,
    title,
    xlabel,
    ylabel,
    figsize=(10, 6),
    horizontal=False
):

    chart_type = "barh" if horizontal else "bar"

    ax = data.plot(
        kind=chart_type,
        figsize=figsize,
        color="#2563EB",
        edgecolor="white"
    )

    ax.set_title(
        title,
        fontsize=14,
        fontweight="bold"
    )

    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)

    if horizontal:

        ax.invert_yaxis()

        ax.xaxis.set_major_formatter(
            StrMethodFormatter("{x:,.0f}")
        )

        ax.grid(axis="x", alpha=0.25)

    else:

        ax.yaxis.set_major_formatter(
            StrMethodFormatter("{x:,.0f}")
        )

        ax.tick_params(axis="x", rotation=45)

        ax.grid(axis="y", alpha=0.25)

    ax.set_axisbelow(True)

    plt.tight_layout()
    plt.show()
    plt.close()


# =====================================================
# QUESTION 1: TOTAL SALES BY REGION
# =====================================================

print_section(
    1,
    "Which region generates the highest sales?"
)

region_sales = (
    df.groupby("region")["sales"]
    .sum()
    .sort_values(ascending=False)
)

print(region_sales.to_string(float_format="{:,.2f}".format))

show_bar_chart(
    region_sales,
    "Total Sales by Region",
    "Region",
    "Total Sales"
)


# =====================================================
# QUESTION 2: TOTAL SALES BY CATEGORY
# =====================================================

print_section(
    2,
    "Which product category generates the highest sales?"
)

category_sales = (
    df.groupby("category")["sales"]
    .sum()
    .sort_values(ascending=False)
)

print(category_sales.to_string(float_format="{:,.2f}".format))

show_bar_chart(
    category_sales,
    "Total Sales by Category",
    "Category",
    "Total Sales"
)


# =====================================================
# QUESTION 3: TOTAL PROFIT BY CATEGORY
# =====================================================

print_section(
    3,
    "Which category generates the highest profit?"
)

category_profit = (
    df.groupby("category")["profit"]
    .sum()
    .sort_values(ascending=False)
)

print(category_profit.to_string(float_format="{:,.2f}".format))

show_bar_chart(
    category_profit,
    "Total Profit by Category",
    "Category",
    "Total Profit"
)


# =====================================================
# QUESTION 4: TOP 10 PRODUCTS BY SALES
# =====================================================

print_section(
    4,
    "Which are the top 10 products by sales?"
)

top_products = (
    df.groupby("product")["sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print(top_products.to_string(float_format="{:,.2f}".format))

show_bar_chart(
    top_products,
    "Top 10 Products by Sales",
    "Total Sales",
    "Product",
    horizontal=True
)


# =====================================================
# QUESTION 5: MONTHLY SALES TREND
# =====================================================

print_section(
    5,
    "How have monthly sales changed over time?"
)

monthly_sales = (
    df.groupby(
        df["order_date"].dt.to_period("M")
    )["sales"]
    .sum()
    .sort_index()
)

print(monthly_sales.to_string(float_format="{:,.2f}".format))

fig, ax = plt.subplots(figsize=(13, 6))

ax.plot(
    monthly_sales.index.to_timestamp(),
    monthly_sales.values,
    marker="o",
    color="#2563EB",
    linewidth=2,
    markersize=4
)

ax.set_title(
    "Monthly Sales Trend",
    fontsize=14,
    fontweight="bold"
)

ax.set_xlabel("Month")
ax.set_ylabel("Total Sales")

ax.yaxis.set_major_formatter(
    StrMethodFormatter("{x:,.0f}")
)

ax.grid(alpha=0.25)

fig.autofmt_xdate()

plt.tight_layout()
plt.show()
plt.close()


# =====================================================
# QUESTION 6: TOP 10 CUSTOMERS BY SALES
# =====================================================

print_section(
    6,
    "Which are the top 10 customers by sales?"
)

top_customers = (
    df.groupby("customer_id")["sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print(top_customers.to_string(float_format="{:,.2f}".format))

show_bar_chart(
    top_customers,
    "Top 10 Customers by Sales",
    "Total Sales",
    "Customer ID",
    horizontal=True
)


# =====================================================
# QUESTION 7: SALESPERSON PERFORMANCE
# =====================================================

print_section(
    7,
    "Which salespeople generate the highest sales?"
)

salesperson_performance = (
    df.groupby("salesperson")["sales"]
    .sum()
    .sort_values(ascending=False)
)

print(
    salesperson_performance.to_string(
        float_format="{:,.2f}".format
    )
)

show_bar_chart(
    salesperson_performance,
    "Salesperson Performance",
    "Total Sales",
    "Salesperson",
    figsize=(
        10,
        max(6, len(salesperson_performance) * 0.4)
    ),
    horizontal=True
)


# =====================================================
# QUESTION 8: DISCOUNT AND PROFIT RELATIONSHIP
# =====================================================

print_section(
    8,
    "What is the relationship between discount and profit?"
)

correlation = df["discount"].corr(df["profit"])

print(
    f"Pearson correlation between discount "
    f"and profit: {correlation:.4f}"
)

if pd.isna(correlation):

    print("Correlation could not be calculated.")

elif correlation < 0:

    print("Discount and profit have a negative linear association.")

elif correlation > 0:

    print("Discount and profit have a positive linear association.")

else:

    print("No linear association was detected.")

print(
    "Correlation alone does not establish that "
    "discounts cause changes in profit."
)

fig, ax = plt.subplots(figsize=(10, 6))

ax.scatter(
    df["discount"] * 100,
    df["profit"],
    color="#2563EB",
    alpha=0.35,
    s=20
)

ax.set_title(
    "Discount vs Profit",
    fontsize=14,
    fontweight="bold"
)

ax.set_xlabel("Discount (%)")
ax.set_ylabel("Profit")

ax.yaxis.set_major_formatter(
    StrMethodFormatter("{x:,.0f}")
)

ax.grid(alpha=0.25)

plt.tight_layout()
plt.show()
plt.close()


# =====================================================
# EDA COMPLETION
# =====================================================

print("\n" + "=" * 60)
print("EDA COMPLETED SUCCESSFULLY")
print("All 8 business analyses completed.")
print("=" * 60)
