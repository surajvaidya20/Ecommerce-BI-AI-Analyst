9. Show me all orders placed in the North region.
SELECT *
FROM sales_data
WHERE Region = 'North';


10. Orders with Sales Greater Than ₹5000
SELECT *
FROM sales_data
WHERE Sales > 5000;


11. Products with Discount Greater Than 20%
SELECT *
FROM sales_data
WHERE Discount > 0.20;


12. Profit Less Than Zero
SELECT *
FROM sales_data
WHERE Profit < 0;


Multiple Conditions (AND)
13. Show Technology products sold in the West region.
SELECT *
FROM sales_data
WHERE Region='West'
AND Category='Technology';


Multiple Conditions (OR)
14. Show all orders from North or South.
SELECT *
FROM sales_data
WHERE Region='North'
OR Region='South';


BETWEEN
15. Show orders with sales between ₹2000 and ₹5000.
SELECT *
FROM sales_data
WHERE Sales BETWEEN 2000 AND 5000;


IN
16. Show orders from North, East and West.
SELECT *
FROM sales_data
WHERE Region IN ('North','East','West');


LIKE
17. Show all products beginning with "Lap"
SELECT *
FROM sales_data
WHERE Product LIKE 'Lap%';


NOT
18. Show every order except South Region.
SELECT *
FROM sales_data
WHERE Region != 'South';






