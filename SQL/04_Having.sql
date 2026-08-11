30. Top 5 Customers by Sales
SELECT
    Customer_ID,
    SUM(Sales) AS Total_Sales
FROM sales_data
GROUP BY Customer_ID
ORDER BY Total_Sales DESC
LIMIT 5;


31. Top 10 Products
SELECT
    Product,
    SUM(Sales) AS Total_Sales
FROM sales_data
GROUP BY Product
ORDER BY Total_Sales DESC
LIMIT 10;


32. Top Salesperson
SELECT
    Salesperson,
    SUM(Sales) AS Total_Sales
FROM sales_data
GROUP BY Salesperson
ORDER BY Total_Sales DESC
LIMIT 5;


33. Lowest Performing Salesperson
SELECT
    Salesperson,
    SUM(Sales) AS Total_Sales
FROM sales_data
GROUP BY Salesperson
ORDER BY Total_Sales ASC
LIMIT 5;


34. Highest Profit Categories
SELECT
    Category,
    SUM(Profit) AS Total_Profit
FROM sales_data
GROUP BY Category
ORDER BY Total_Profit DESC;


HAVING
35. Show only regions where sales are greater than ₹5,00,000.
SELECT
    Region,
    SUM(Sales) AS Total_Sales
FROM sales_data
GROUP BY Region
HAVING SUM(Sales) > 500000;


36. Categories with Average Discount Above 15%
SELECT
    Category,
    AVG(Discount) AS Avg_Discount
FROM sales_data
GROUP BY Category
HAVING AVG(Discount) > 0.15;


37. Customers with More Than 5 Orders
SELECT
    Customer_ID,
    COUNT(*) AS Total_Orders
FROM sales_data
GROUP BY Customer_ID
HAVING COUNT(*) > 5;


38. Regions Ordered by Profit
SELECT
    Region,
    SUM(Profit) AS Total_Profit
FROM sales_data
GROUP BY Region
ORDER BY Total_Profit DESC;


39. Monthly Revenue (Highest First)
SELECT
    Month,
    SUM(Sales) AS Monthly_Sales
FROM sales_data
GROUP BY Month
ORDER BY Monthly_Sales DESC;


40. Top 3 Categories by Quantity Sold
SELECT
    Category,
    SUM(Quantity) AS Total_Quantity
FROM sales_data
GROUP BY Category
ORDER BY Total_Quantity DESC
LIMIT 3;


