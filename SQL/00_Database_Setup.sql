
-- =====================================================
-- PROJECT: E-commerce Business Intelligence & AI Analyst
-- DATABASE: PostgreSQL
-- PURPOSE: Create the sales table
-- =====================================================

-- Prerequisite:
-- Create a PostgreSQL database named sales_performance
-- and connect to it before executing this script.

CREATE TABLE IF NOT EXISTS public.sales (
    order_id VARCHAR(50),
    order_date DATE,
    customer_id VARCHAR(50),
    city VARCHAR(100),
    region VARCHAR(100),
    segment VARCHAR(100),
    category VARCHAR(100),
    product VARCHAR(200),
    quantity INTEGER,
    unit_price NUMERIC(12, 2),
    discount NUMERIC(6, 4),
    sales NUMERIC(14, 2),
    profit NUMERIC(14, 2),
    salesperson VARCHAR(100),
    year INTEGER,
    month VARCHAR(20),
    month_number INTEGER,
    quarter INTEGER
);

-- =====================================================
-- DATA IMPORT
-- =====================================================

-- Import the following CSV using PostgreSQL psql:
--
-- Dataset/Clean_Sales_Performance_Dataset_Validated.csv
--
-- Detailed import instructions are provided in README.md.
-- Import only once to avoid duplicate records.


-- =====================================================
-- VERIFY IMPORTED DATA
-- =====================================================

SELECT COUNT(*) AS total_rows
FROM public.sales;

SELECT
    COUNT(DISTINCT order_id) AS total_orders,
    SUM(sales) AS total_sales,
    SUM(profit) AS total_profit,
    ROUND(
        SUM(profit) * 100.0
        / NULLIF(SUM(sales), 0),
        2
    ) AS profit_margin
FROM public.sales;
