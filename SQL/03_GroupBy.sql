Total Sales by Region
19. Which region generates the highest revenue?
SELECT
    Region,
    SUM(Sales) AS Total_Sales
FROM sales_data
GROUP BY Region;


20. Total Profit by Region
SELECT
    Region,
    SUM(Profit) AS Total_Profit
FROM sales_data
GROUP BY Region;


21. Sales by Category
SELECT
    Category,
    SUM(Sales) AS Total_Sales
FROM sales_data
GROUP BY Category;


22. Profit By Category 
SELECT
    Category,
    SUM(Profit) AS Total_Profit
FROM sales_data
GROUP BY Category;


23. Number of Orders by Region
SELECT
    Region,
    COUNT(*) AS Total_Orders
FROM sales_data
GROUP BY Region;


24. Average Sales by Region
SELECT
    Region,
    AVG(Sales) AS Average_Sales
FROM sales_data
GROUP BY Region;


25. Sales by Salesperson
SELECT
    Salesperson,
    SUM(Sales) AS Total_Sales
FROM sales_data
GROUP BY Salesperson;


26. Profit by Salesperson
SELECT
    Salesperson,
    SUM(Profit) AS Total_Profit
FROM sales_data
GROUP BY Salesperson;


27. Quantity Sold by Category
SELECT
    Category,
    SUM(Quantity) AS Total_Quantity
FROM sales_data
GROUP BY Category;


28. Average Discount by Category
SELECT
    Category,
    AVG(Discount) AS Average_Discount
FROM sales_data
GROUP BY Category;


29. Monthly Sales
SELECT
    Month,
    SUM(Sales) AS Monthly_Sales
FROM sales_data
GROUP BY Month;






