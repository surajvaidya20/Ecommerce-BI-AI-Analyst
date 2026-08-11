import pandas as pd
import numpy as np

# Load the Excel dataset
df = pd.read_excel("Dataset/Sales_Performance_Dataset.xlsx")

# 1. Check Missing Values
print("\n" + "="*60)
print("MISSING VALUES")
print("="*60)

print(df.isnull().sum())


# 2. Check Duplicate Rows
print("\n" + "="*60)
print("DUPLICATE RECORDS")
print("="*60)

duplicates = df.duplicated().sum()

print("Number of duplicate rows:", duplicates)


# 3. Converting Order Date type
print("\n" + "="*60)
print("CONVERTING DATE")
print("="*60)

df["Order_Date"] = pd.to_datetime(df["Order_Date"])

print(df["Order_Date"].dtype)


# 4. Create New Date Colums
print("\n" + "="*60)
print("CREATING DATE FEATURES")
print("="*60)

df["Year"] = df["Order_Date"].dt.year

df["Month"] = df["Order_Date"].dt.month_name()

df["Quarter"] = df["Order_Date"].dt.quarter

print(df[["Order_Date","Year","Month","Quarter"]].head())


# 5. Check Numeric Columns, (Invalid values)
print("\n" + "="*60)
print("CHECKING FOR INVALID VALUES")
print("="*60)

print("Negative Sales:", (df["Sales"] < 0).sum())

print("Negative Profit:", (df["Profit"] < 0).sum())

print("Negative Quantity:", (df["Quantity"] < 0).sum())


# 6. Check Unique Categories/Values
print("\n" + "="*60)
print("UNIQUE VALUES")
print("="*60)

print("Regions")

print(df["Region"].unique())

print()

print("Categories")

print(df["Category"].unique())

print()

print("Segments")

print(df["Segment"].unique())


# Display the first 5 rows
print(df.head())

# Display the shape
print("\nShape of Dataset:")
print(df.shape)

# Display columns
print("\nColumns:")
print(df.columns)

# Dataset information
print("\nDataset Information:")
df.info()


# DATA VALIDATION
# 1. Check for Unique Order IDs
print("\n" + "="*60)
print("ORDER ID VALIDATION")
print("="*60)

print("Total Orders:", len(df))
print("Unique Order IDs:", df["Order_ID"].nunique())

# 2. Check sales Stastics
print("\n" + "="*60)
print("SALES SUMMARY")
print("="*60)

print(df["Sales"].describe())


# 3. Validate Discounts
print("\n" + "="*60)
print("DISCOUNT VALIDATION")
print("="*60)

print("Minimum Discount:", df["Discount"].min())
print("Maximum Discount:", df["Discount"].max())


# 4. Check Category Distribution
print("\n" + "="*60)
print("CATEGORY DISTRIBUTION")
print("="*60)

print(df["Category"].value_counts())


# 5. Region Distribution
print("\n" + "="*60)
print("REGION DISTRIBUTION")
print("="*60)

print(df["Region"].value_counts())


# Save dataset
df.to_csv(
    "Dataset/Clean_Sales_Performance_Dataset.csv",
    index=False
)

print("\nClean dataset saved successfully.")