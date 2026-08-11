CASE WHEN (Classify Orders)

41. Classify each order based on its sales amount.
SELECT
    Order_ID,
    Sales,
    CASE
        WHEN Sales >= 5000 THEN 'High Value'
        WHEN Sales >= 2000 THEN 'Medium Value'
        ELSE 'Low Value'
    END AS Order_Category
FROM sales_data;


42. CASE WHEN with Profit
SELECT
    Order_ID,
    Profit,
    CASE
        WHEN Profit > 0 THEN 'Profit'
        WHEN Profit = 0 THEN 'Break Even'
        ELSE 'Loss'
    END AS Profit_Status
FROM sales_data;


 ROW_NUMBER()

43. Assign a unique number to each order based on sales.
SELECT
    Order_ID,
    Sales,
    ROW_NUMBER() OVER (ORDER BY Sales DESC) AS Row_Num
FROM sales_data;


 RANK()

44. Rank orders based on sales.
SELECT
    Order_ID,
    Sales,
    RANK() OVER (ORDER BY Sales DESC) AS Sales_Rank
FROM sales_data;


45. DENSE_RANK()
SELECT
    Order_ID,
    Sales,
    DENSE_RANK() OVER (ORDER BY Sales DESC) AS Sales_Rank
FROM sales_data;


46. Top Salesperson Using RANK
SELECT
    Salesperson,
    SUM(Sales) AS Total_Sales,
    RANK() OVER (ORDER BY SUM(Sales) DESC) AS Sales_Rank
FROM sales_data
GROUP BY Salesperson;


47. Running Total of Sales
SELECT
    Order_Date,
    Sales,
    SUM(Sales) OVER (
        ORDER BY Order_Date
    ) AS Running_Total
FROM sales_data;


48. Average Sales by Region
SELECT
    Region,
    Sales,
    AVG(Sales) OVER (PARTITION BY Region) AS Avg_Region_Sales
FROM sales_data;


Common Table Expression (CTE)

49. Find regions with sales above the overall regional average.
WITH RegionalSales AS
(
    SELECT
        Region,
        SUM(Sales) AS Total_Sales
    FROM sales_data
    GROUP BY Region
)

SELECT *
FROM RegionalSales
WHERE Total_Sales >
(
    SELECT AVG(Total_Sales)
    FROM RegionalSales
);


50. Top 5 Customers Using a CTE
WITH CustomerSales AS
(
    SELECT
        Customer_ID,
        SUM(Sales) AS Total_Sales
    FROM sales_data
    GROUP BY Customer_ID
)

SELECT *
FROM CustomerSales
ORDER BY Total_Sales DESC
LIMIT 5;
