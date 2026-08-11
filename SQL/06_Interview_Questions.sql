Top 5 Customers by Profit

51. Which customers generate the highest profit?
SELECT
    Customer_ID,
    SUM(Profit) AS Total_Profit
FROM sales_data
GROUP BY Customer_ID
ORDER BY Total_Profit DESC
LIMIT 5;


52. Monthly Sales and Profit
How did sales and profit perform each month?
SELECT
    Year,
    Month,
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit
FROM sales_data
GROUP BY Year, Month
ORDER BY Year, Month;


53. Region-wise Category Sales
Which category performs best in each region?
SELECT
    Region,
    Category,
    SUM(Sales) AS Total_Sales
FROM sales_data
GROUP BY Region, Category
ORDER BY Region, Total_Sales DESC;


54. Average Profit Margin by Category
Which category has the best profit margin?
SELECT
    Category,
    ROUND((SUM(Profit) / SUM(Sales)) * 100, 2) AS Profit_Margin_Percentage
FROM sales_data
GROUP BY Category;


55. Salesperson Performance
How is each salesperson performing?
SELECT
    Salesperson,
    COUNT(*) AS Total_Orders,
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit,
    AVG(Sales) AS Average_Order_Value
FROM sales_data
GROUP BY Salesperson
ORDER BY Total_Sales DESC;


56. Top 10 Products by Quantity Sold
SELECT
    Product,
    SUM(Quantity) AS Total_Quantity
FROM sales_data
GROUP BY Product
ORDER BY Total_Quantity DESC
LIMIT 10;


57. Customers with Negative Profit Orders
Which customers have placed loss-making orders?
SELECT
    Customer_ID,
    SUM(Profit) AS Total_Profit
FROM sales_data
GROUP BY Customer_ID
HAVING SUM(Profit) < 0;


58. Region-wise Average Discount
SELECT
    Region,
    ROUND(AVG(Discount) * 100, 2) AS Average_Discount_Percentage
FROM sales_data
GROUP BY Region
ORDER BY Average_Discount_Percentage DESC;

59. Top 3 Sales Months
SELECT
    Year,
    Month,
    SUM(Sales) AS Total_Sales
FROM sales_data
GROUP BY Year, Month
ORDER BY Total_Sales DESC
LIMIT 3;


60. Complete KPI Dashboard Query
SELECT
    COUNT(*) AS Total_Orders,
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit,
    SUM(Quantity) AS Total_Quantity,
    AVG(Sales) AS Average_Order_Value,
    ROUND(AVG(Discount) * 100, 2) AS Average_Discount_Percentage
FROM sales_data;