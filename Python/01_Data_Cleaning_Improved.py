
"""
Improved data cleaning and validation for the Sales Performance project.

Usage:
    python Python/01_Data_Cleaning_Improved.py

Preferred input:
    Dataset/Sales_Performance_Dataset.xlsx

Outputs:
    Dataset/Clean_Sales_Performance_Dataset_Validated.csv
    Reports/Data_Quality_Report.txt

This script flags suspicious records without automatically deleting rows
or overwriting Sales and Profit with recalculated values.
"""

from pathlib import Path

import pandas as pd


# ==========================================
# 1. Project configuration
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

if BASE_DIR.name == "Python":
    PROJECT_DIR = BASE_DIR.parent
else:
    PROJECT_DIR = BASE_DIR

DATASET_DIR = PROJECT_DIR / "Dataset"
REPORTS_DIR = PROJECT_DIR / "Reports"

CANDIDATE_INPUTS = [
    DATASET_DIR / "Sales_Performance_Dataset.xlsx",
    PROJECT_DIR / "Sales_Performance_Dataset.xlsx",
    PROJECT_DIR / "Sales_Performance_Dataset(1).xlsx",
]

DATASET_DIR.mkdir(parents=True, exist_ok=True)
REPORTS_DIR.mkdir(parents=True, exist_ok=True)


# ==========================================
# 2. Locate and load source dataset
# ==========================================

input_path = next(
    (p for p in CANDIDATE_INPUTS if p.exists()),
    None
)

if input_path is None:
    raise FileNotFoundError(
        "Could not find Sales_Performance_Dataset.xlsx. "
        "Place the source Excel file inside the Dataset folder."
    )

df = pd.read_excel(input_path)

original_rows, original_columns = df.shape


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
    "Salesperson"
]

missing_columns = [
    col for col in required_columns
    if col not in df.columns
]

if missing_columns:
    raise ValueError(
        f"Required columns missing from source: "
        f"{missing_columns}"
    )


# ==========================================
# 4. Normalize text columns
# ==========================================

text_columns = [
    "Order_ID",
    "Customer_ID",
    "City",
    "Region",
    "Segment",
    "Category",
    "Product",
    "Salesperson"
]

for col in text_columns:
    df[col] = df[col].astype("string").str.strip()


# ==========================================
# 5. Validate dates and numeric fields
# ==========================================

df["Order_Date"] = pd.to_datetime(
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

for col in numeric_columns:
    df[col] = pd.to_numeric(
        df[col],
        errors="coerce"
    )


# ==========================================
# 6. Data quality checks
# ==========================================

missing_by_column = df.isna().sum()

exact_duplicate_rows = int(
    df.duplicated().sum()
)

duplicate_order_ids = int(
    df["Order_ID"].duplicated(keep=False).sum()
)

invalid_dates = int(
    df["Order_Date"].isna().sum()
)

negative_quantity = int(
    (df["Quantity"] < 0).sum()
)

nonpositive_unit_price = int(
    (df["Unit_Price"] <= 0).sum()
)

negative_sales = int(
    (df["Sales"] < 0).sum()
)

negative_profit = int(
    (df["Profit"] < 0).sum()
)

discount_out_of_range = int(
    (
        (df["Discount"] < 0)
        | (df["Discount"] > 1)
    ).sum()
)


# ==========================================
# 7. Sales formula reconciliation
# ==========================================

# Report discrepancies without overwriting
# the original business values.

expected_sales = (
    df["Quantity"]
    * df["Unit_Price"]
    * (1 - df["Discount"])
)

sales_difference = (
    df["Sales"] - expected_sales
).abs()

sales_formula_mismatches = int(
    (sales_difference > 0.02)
    .fillna(False)
    .sum()
)

max_sales_difference = (
    float(sales_difference.max())
    if sales_difference.notna().any()
    else float("nan")
)


# ==========================================
# 8. Feature engineering
# ==========================================

df["Year"] = (
    df["Order_Date"].dt.year.astype("Int64")
)

df["Month"] = (
    df["Order_Date"].dt.month_name()
)

df["Month_Number"] = (
    df["Order_Date"].dt.month.astype("Int64")
)

df["Quarter"] = (
    df["Order_Date"].dt.quarter.astype("Int64")
)


# ==========================================
# 9. Export validated dataset
# ==========================================

output_csv = (
    DATASET_DIR
    / "Clean_Sales_Performance_Dataset_Validated.csv"
)

report_path = (
    REPORTS_DIR
    / "Data_Quality_Report.txt"
)

df.to_csv(
    output_csv,
    index=False,
    date_format="%Y-%m-%d"
)


# ==========================================
# 10. Generate data quality report
# ==========================================

relative_input = (
    input_path.relative_to(PROJECT_DIR).as_posix()
)

relative_output = (
    output_csv.relative_to(PROJECT_DIR).as_posix()
)

report_lines = [
    "SALES PERFORMANCE DATA QUALITY REPORT",
    "=" * 40,

    f"Input file: {relative_input}",
    f"Output file: {relative_output}",

    f"Rows: {original_rows}",
    f"Source columns: {original_columns}",
    f"Output columns: {df.shape[1]}",

    f"Exact duplicate rows: {exact_duplicate_rows}",

    f"Rows with duplicated Order_ID "
    f"(all occurrences): {duplicate_order_ids}",

    f"Invalid/missing Order_Date: {invalid_dates}",

    f"Negative Quantity rows: {negative_quantity}",

    f"Non-positive Unit_Price rows: "
    f"{nonpositive_unit_price}",

    f"Negative Sales rows: {negative_sales}",

    f"Negative Profit rows "
    f"(may be valid losses): {negative_profit}",

    f"Discount outside [0, 1]: "
    f"{discount_out_of_range}",

    f"Sales formula mismatches above "
    f"0.02 currency units: {sales_formula_mismatches}",

    f"Maximum absolute Sales formula difference: "
    f"{max_sales_difference:.6f}",

    "",
    "Missing values by column:",
]

report_lines.extend(
    f"  {col}: {int(count)}"
    for col, count in missing_by_column.items()
)

report_lines += [
    "",
    "Notes:",
    "- No rows were automatically deleted.",
    "- Sales and Profit values were not overwritten.",
    "- Negative Profit can represent a genuine loss "
    "and should be analyzed, not removed automatically.",
    "- Confirm the discount scale and sales formula "
    "against the business rules before treating flags as errors.",
]

report_path.write_text(
    "\n".join(report_lines),
    encoding="utf-8"
)


# ==========================================
# 11. Display execution summary
# ==========================================

print("\n".join(report_lines))

print("\n" + "=" * 65)
print("DATA CLEANING AND VALIDATION COMPLETED")
print("=" * 65)

print(f"Input records: {original_rows}")
print(f"Output records: {len(df)}")
print(f"Output columns: {df.shape[1]}")

print(
    f"Validated dataset: "
    f"{output_csv.relative_to(PROJECT_DIR).as_posix()}"
)

print(
    f"Data quality report: "
    f"{report_path.relative_to(PROJECT_DIR).as_posix()}"
)

print("=" * 65)
