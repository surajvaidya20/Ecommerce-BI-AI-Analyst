
"""
Independent data quality validation for the
Sales Performance Analytics project.

Usage:
    python Python/validate_data.py
"""

from pathlib import Path

import pandas as pd


# ==========================================
# 1. Configure portable file path
# ==========================================

PROJECT_DIR = Path(__file__).resolve().parent.parent

file_path = (
    PROJECT_DIR
    / "Dataset"
    / "Clean_Sales_Performance_Dataset_Validated.csv"
)

if not file_path.is_file():
    raise FileNotFoundError(
        f"Validated dataset not found: {file_path}"
    )


# ==========================================
# 2. Load validated dataset
# ==========================================

df = pd.read_csv(file_path)

print("=" * 65)
print("SALES PERFORMANCE DATA VALIDATION")
print("=" * 65)

print(f"Dataset: {file_path.name}")
print(f"Total rows: {len(df)}")
print(f"Total columns: {len(df.columns)}")


# ==========================================
# 3. Validate required columns
# ==========================================

required_columns = [
    "Order_ID",
    "Order_Date",
    "Customer_ID",
    "City",
    "Region",
    "Segment",
    "Category",
    "Product",
    "Quantity",
    "Unit_Price",
    "Discount",
    "Sales",
    "Profit",
    "Salesperson",
    "Year",
    "Month",
    "Month_Number",
    "Quarter"
]

missing_columns = [
    col for col in required_columns
    if col not in df.columns
]

if missing_columns:
    raise ValueError(
        f"Missing required columns: {missing_columns}"
    )


# ==========================================
# 4. Data quality calculations
# ==========================================

dates = pd.to_datetime(
    df["Order_Date"],
    errors="coerce"
)

numeric_columns = [
    "Quantity",
    "Unit_Price",
    "Discount",
    "Sales",
    "Profit"
]

numeric = df[numeric_columns].apply(
    pd.to_numeric,
    errors="coerce"
)

invalid_numeric = int(
    numeric.isna().sum().sum()
)

expected_sales = (
    numeric["Quantity"]
    * numeric["Unit_Price"]
    * (1 - numeric["Discount"])
)

sales_difference = (
    numeric["Sales"] - expected_sales
).abs()

max_difference = sales_difference.max()


# ==========================================
# 5. Define validation tests
# ==========================================

checks = [
    (
        "Expected row count",
        len(df),
        5000
    ),
    (
        "Expected column count",
        len(df.columns),
        18
    ),
    (
        "Missing values",
        int(df.isna().sum().sum()),
        0
    ),
    (
        "Exact duplicate rows",
        int(df.duplicated().sum()),
        0
    ),
    (
        "Duplicate order IDs",
        int(
            df["Order_ID"]
            .duplicated(keep=False)
            .sum()
        ),
        0
    ),
    (
        "Invalid dates",
        int(dates.isna().sum()),
        0
    ),
    (
        "Missing or invalid numeric values",
        invalid_numeric,
        0
    ),
    (
        "Negative quantities",
        int((numeric["Quantity"] < 0).sum()),
        0
    ),
    (
        "Non-positive unit prices",
        int((numeric["Unit_Price"] <= 0).sum()),
        0
    ),
    (
        "Negative sales",
        int((numeric["Sales"] < 0).sum()),
        0
    ),
    (
        "Invalid discounts",
        int(
            (
                (numeric["Discount"] < 0)
                | (numeric["Discount"] > 1)
            ).sum()
        ),
        0
    ),
    (
        "Sales formula mismatches",
        int((sales_difference > 0.02).sum()),
        0
    )
]


# ==========================================
# 6. Execute validation tests
# ==========================================

passed = 0

print("\nDATA QUALITY CHECKS")
print("-" * 65)

for name, actual, expected in checks:

    success = actual == expected

    if success:
        passed += 1

    status = "PASS" if success else "FAIL"

    print(
        f"[{status}] {name}: {actual} "
        f"(Expected: {expected})"
    )


# ==========================================
# 7. Additional observations
# ==========================================

print("\nADDITIONAL OBSERVATIONS")
print("-" * 65)

print(
    "Negative profit rows:",
    int((numeric["Profit"] < 0).sum())
)

print(
    "Maximum sales formula difference:",
    f"{max_difference:.6f}"
)

# Negative profit can represent a valid
# business loss, so it is not a failure.


# ==========================================
# 8. Business KPI verification
# ==========================================

total_sales = numeric["Sales"].sum()
total_profit = numeric["Profit"].sum()
total_orders = df["Order_ID"].nunique()

profit_margin = (
    total_profit / total_sales * 100
    if total_sales != 0
    else 0
)

print("\nBUSINESS KPI SUMMARY")
print("-" * 65)

print(f"Total Sales: {total_sales:,.2f}")
print(f"Total Profit: {total_profit:,.2f}")
print(f"Total Orders: {total_orders:,}")
print(f"Profit Margin: {profit_margin:.2f}%")


# ==========================================
# 9. Final validation summary
# ==========================================

print("\n" + "=" * 65)

print(f"Tests passed: {passed}/{len(checks)}")

if passed == len(checks):
    print("DATA VALIDATION SUCCESSFUL")
else:
    print("DATA VALIDATION FAILED")

print("=" * 65)

if passed != len(checks):
    raise SystemExit(1)
