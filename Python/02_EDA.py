import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Dataset/Clean_Sales_Performance_Dataset.csv")
print("Dataset Loaded Successfully")
print(df.head())

print ("="*60)
print("EDA STARTED")
print("="*60)

print(df.head())

print("\nShapes:")
print(df.shape)

# 1. Which Region Generates the Highest Sales?
print("\n========== Question 1 ==========")
print("Total Sales by Region\n")

region_sales = df.groupby("Region")["Sales"].sum().sort_values(ascending=False)

print(region_sales)

region_sales.plot(kind="bar", figsize=(8,5))

plt.title("Total Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales")
plt.show()

# 2. Which Product Category Generates the Highest Revenue?
print("\n========== Question 2 ==========")
print("Sales by Category\n")

category_sales = df.groupby("Category")["Sales"].sum().sort_values(ascending=False)

print(category_sales)

category_sales.plot(kind="bar", figsize=(8,5))

plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.show()

# 3. Which Category Makes the Highest Profit?
print("\n========== Question 3 ==========")
print("Profit by Category\n")

category_profit = df.groupby("Category")["Profit"].sum().sort_values(ascending=False)

print(category_profit)

category_profit.plot(kind="bar", figsize=(8,5))

plt.title("Profit by Category")
plt.xlabel("Category")
plt.ylabel("Profit")
plt.show()

# 4. Top 10 Best Selling Products
print("\n========== Question 4 ==========")
print("Top 10 Products\n")

top_products = (
    df.groupby("Product")["Sales"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
)

print(top_products)

top_products.plot(kind="bar", figsize=(10,5))

plt.title("Top 10 Products by Sales")
plt.xlabel("Product")
plt.ylabel("Sales")
plt.show()

# 5. Monthly Sales Trend
print("\n========== Question 5 ==========")
print("Monthly Sales\n")

monthly_sales = df.groupby("Month")["Sales"].sum()

print(monthly_sales)

monthly_sales.plot(kind="line", marker="o", figsize=(10,5))

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.grid(True)

plt.show()

# 6. Top 10 Customers
print("\n========== Question 6 ==========")
print("Top Customers\n")

top_customers = (
    df.groupby("Customer_ID")["Sales"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
)

print(top_customers)

top_customers.plot(kind="bar", figsize=(10,5))

plt.title("Top 10 Customers")
plt.xlabel("Customer")
plt.ylabel("Sales")
plt.show()

# 7. Salesperson Performance (top performers)
print("\n========== Question 7 ==========")
print("Salesperson Performance\n")

salesperson = (
    df.groupby("Salesperson")["Sales"]
      .sum()
      .sort_values(ascending=False)
)

print(salesperson)

salesperson.plot(kind="bar", figsize=(10,5))

plt.title("Sales by Salesperson")
plt.xlabel("Salesperson")
plt.ylabel("Sales")
plt.show()

# 8. Does Discount Reduce Profit?
print("\n========== Question 8 ==========")

correlation = df["Discount"].corr(df["Profit"])

print("Correlation between Discount and Profit:")

print(correlation)

# Visualise
plt.figure(figsize=(8,5))

plt.scatter(df["Discount"], df["Profit"])

plt.title("Discount vs Profit")

plt.xlabel("Discount")

plt.ylabel("Profit")

plt.show()