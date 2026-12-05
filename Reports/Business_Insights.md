
# E-commerce Business Intelligence & AI Analyst
## Business Insights Report

---

## 1. Executive Summary

This report presents an analysis of e-commerce sales
performance, profitability, regional performance, product
performance, customer behavior, and discount effectiveness.

The analysis is based on 5,000 validated sales records
covering January 2022 through December 2024.

Python, Pandas, PostgreSQL, and Power BI were used to
process, analyze, and visualize the dataset.

An AI Business Analyst was also developed using Google
Gemini, LangChain, and LangGraph to support natural
language business queries.

---

## 2. Dataset Overview

| Metric | Value |
|---|---:|
| Original Records | 5,000 |
| Validated Records | 5,000 |
| Processed Columns | 18 |
| Data Retention | 100% |
| Start Date | 2022-01-01 |
| End Date | 2024-12-31 |
| Regions | 4 |
| Product Categories | 3 |
| Salespeople | 10 |
| Months Analyzed | 36 |

The data validation process identified no missing values,
duplicate orders, invalid dates, or sales calculation
discrepancies exceeding the configured tolerance.

Monetary values are reported in the dataset's original
units without assuming a specific currency.

---

## 3. Key Performance Indicators

| KPI | Value |
|---|---:|
| Total Sales | 14,748,807.52 |
| Total Profit | 4,106,535.50 |
| Total Orders | 5,000 |
| Profit Margin | 27.84% |
| Average Order Value | 2,949.76 |

### KPI Definitions

- Total Sales = SUM(Sales)
- Total Profit = SUM(Profit)
- Total Orders = COUNT(DISTINCT Order_ID)
- Profit Margin = Total Profit / Total Sales * 100
- Average Order Value = Total Sales / Total Orders

The four primary KPIs were cross-verified across Python,
PostgreSQL, and Power BI.

---

## 4. Regional Sales Performance

### Business Question

Which region generates the highest sales?

### Analytical Results

| Region | Total Sales | Total Profit |
|---|---:|---:|
| West | 3,814,333.57 | 1,057,098.62 |
| South | 3,698,887.55 | 1,029,058.36 |
| East | 3,659,768.79 | 1,031,728.85 |
| North | 3,575,817.61 | 988,649.67 |

### Key Findings

- West generates the highest sales and total profit.
- West contributes approximately 25.86% of total sales.
- North generates the lowest regional sales.
- East achieves the highest regional profit margin,
  approximately 28.19%.
- Sales are relatively evenly distributed across regions.

### Business Impact

Regional performance should be evaluated using both
revenue and profitability rather than revenue alone.

### Recommendations

- Investigate the factors behind West's sales performance.
- Examine East's pricing, discount, and product mix.
- Identify potential growth opportunities in North.
- Evaluate regional investments using profitability and
  expected returns.

---

## 5. Product Category Sales Performance

### Business Question

Which product category generates the highest revenue?

### Analytical Results

| Category | Total Sales |
|---|---:|
| Technology | 5,043,766.41 |
| Furniture | 4,881,935.33 |
| Office Supplies | 4,823,105.78 |

### Key Findings

- Technology is the leading category by sales.
- Technology contributes approximately 34.20% of revenue.
- Furniture ranks second.
- Office Supplies ranks third.
- Revenue is relatively balanced across all categories.

### Business Impact

The balanced revenue distribution indicates that no single
category overwhelmingly dominates the dataset.

### Recommendations

- Evaluate inventory requirements for Technology products.
- Investigate growth opportunities in Furniture and
  Office Supplies.
- Compare sales volume, margins, and inventory turnover
  before increasing category-level investment.

---

## 6. Product Category Profitability

### Business Question

Which product category generates the highest profit?

### Analytical Results

| Category | Total Profit |
|---|---:|
| Technology | 1,410,851.40 |
| Furniture | 1,357,673.48 |
| Office Supplies | 1,338,010.62 |

### Key Findings

- Technology generates the highest total profit.
- Furniture ranks second in total profit.
- Office Supplies generates the lowest total profit.
- The category ranking is consistent for both sales
  and total profit.

### Business Impact

Revenue and profitability should be monitored together
to support product portfolio decisions.

### Recommendations

- Evaluate product-level profit margins within Technology.
- Review pricing and discount strategies across categories.
- Consider profitability alongside demand when allocating
  inventory and marketing budgets.

---

## 7. Top 10 Products by Sales

### Business Question

Which products generate the highest revenue?

### Analytical Results

| Rank | Product | Total Sales |
|---:|---|---:|
| 1 | Keyboard | 1,364,205.52 |
| 2 | Stapler | 1,349,258.08 |
| 3 | Desk | 1,343,812.10 |
| 4 | Mouse | 1,262,923.93 |
| 5 | Paper | 1,242,810.33 |
| 6 | Monitor | 1,221,825.53 |
| 7 | Bookcase | 1,210,529.31 |
| 8 | Chair | 1,201,259.47 |
| 9 | Laptop | 1,194,811.43 |
| 10 | Table | 1,126,334.45 |

### Key Findings

- Keyboard is the highest-revenue product.
- Stapler and Desk rank second and third.
- The leading products span multiple product categories.

### Business Impact

Product-level sales analysis helps identify important
revenue contributors and supports inventory planning.

### Recommendations

- Monitor stock availability for high-revenue products.
- Compare product-level profit margins before increasing
  promotional spending.
- Investigate product bundling opportunities.
- Consider sales quantity and inventory turnover alongside
  revenue when evaluating product demand.

---

## 8. Monthly Sales Trends

### Business Question

How have sales changed over time?

### Analytical Results

The analysis covers 36 consecutive months from
January 2022 through December 2024.

| Metric | Period | Total Sales |
|---|---|---:|
| Highest Monthly Sales | September 2024 | 502,910.36 |
| Lowest Monthly Sales | January 2022 | 314,670.14 |

### Key Findings

- September 2024 records the highest monthly sales.
- January 2022 records the lowest monthly sales.
- Monthly revenue fluctuates throughout the three-year
  observation period.
- The results do not establish a consistent seasonal
  pattern without additional analysis.

### Business Impact

Historical monthly sales provide a foundation for
performance monitoring and demand planning.

### Recommendations

- Investigate the factors associated with peak sales months.
- Compare the same calendar months across different years.
- Evaluate seasonal patterns before adjusting inventory.
- Develop and validate forecasting models using historical
  monthly sales data.

---

## 9. Customer Sales Performance

### Business Question

Which customers generate the highest revenue?

### Key Findings

- The highest-revenue customer generates 53,322.96 in sales.
- The second-highest customer generates 49,908.60.
- The third-highest customer generates 48,189.27.
- The highest-revenue customer contributes approximately
  0.36% of overall sales.

Individual customer identifiers are omitted from this
report to minimize unnecessary disclosure.

### Business Impact

Customer-level analysis can support customer segmentation,
retention planning, and revenue concentration analysis.

### Recommendations

- Identify customers with high lifetime value.
- Evaluate customer profitability and purchase frequency.
- Develop targeted customer retention initiatives.
- Investigate customer concentration before prioritizing
  loyalty programs.

---

## 10. Salesperson Performance

### Business Question

Which salespeople generate the highest sales?

### Analytical Results

| Rank | Salesperson | Total Sales |
|---:|---|---:|
| 1 | Sales_7 | 1,568,858.12 |
| 2 | Sales_8 | 1,516,987.39 |
| 3 | Sales_5 | 1,500,655.95 |
| 4 | Sales_10 | 1,484,688.09 |
| 5 | Sales_9 | 1,481,975.56 |
| 6 | Sales_3 | 1,475,577.96 |
| 7 | Sales_6 | 1,454,524.94 |
| 8 | Sales_4 | 1,448,284.78 |
| 9 | Sales_1 | 1,436,317.77 |
| 10 | Sales_2 | 1,380,936.96 |

### Key Findings

- Sales_7 generates the highest total sales.
- Sales_8 ranks second.
- Sales_2 generates the lowest total sales.
- Sales performance varies across representatives.

### Business Impact

Salesperson-level analysis provides an initial view
of individual revenue contributions.

### Recommendations

- Investigate successful sales practices.
- Identify appropriate coaching opportunities.
- Evaluate profitability, territory size, customer
  allocation, and sales targets alongside revenue.
- Avoid making performance or compensation decisions
  based solely on total sales.

---

## 11. Discount and Profit Relationship

### Business Question

What is the relationship between discount and profit?

### Analytical Results

| Metric | Value |
|---|---:|
| Pearson Correlation | -0.3264 |
| Direction | Negative |
| Relationship | Modest Negative Linear Association |

### Key Findings

- Higher discounts are associated with lower profit
  values in the dataset.
- The relationship is not perfectly linear.
- Correlation does not establish causation.
- Product category, quantity, unit price, and other
  factors may influence the observed relationship.

### Business Impact

Discount effectiveness should be evaluated using
profitability rather than sales revenue alone.

### Recommendations

- Monitor the profit margins of discounted products.
- Compare profitability across discount levels.
- Analyze discount effectiveness by product category.
- Control for quantity and unit price in further analysis.
- Test promotional strategies before implementing
  broad discount policy changes.

---

## 12. Power BI Business Intelligence Dashboard

The interactive Power BI dashboard provides centralized
monitoring of business performance.

### Dashboard Components

- Total Sales KPI
- Total Profit KPI
- Total Orders KPI
- Profit Margin KPI
- Monthly Sales Trend
- Sales by Region
- Top 10 Products by Sales
- Customer Segment Distribution
- Sales by Category

### Interactive Filters

- Year
- Region
- Category

### Dashboard Preview

![Power BI Dashboard](../Screenshots/Dashboard.png)

The dashboard supports interactive exploration of
sales and profitability across business dimensions.

---

## 13. AI Business Analyst

The AI Business Analyst extends the traditional BI
workflow by enabling natural language business queries.

### Example Business Questions

- Which region generates the highest sales?
- What was the total profit in 2023?
- Which are the top five products by sales?
- What are the overall business KPIs?

### AI Workflow

1. Accept a natural language business question.
2. Generate PostgreSQL using Google Gemini and LangChain.
3. Validate generated SQL using SQLGlot.
4. Apply limited deterministic correction when permitted.
5. Execute validated SQL using a restricted database role.
6. Return query results locally.
7. Generate AI insights for approved aggregate results.

LangGraph manages workflow orchestration and conditional
execution.

### AI Analyst Preview

![AI Business Analyst](../Screenshots/AI_Analyst.png)

### Business Value

- Reduces the need to manually write SQL for supported
  analytical questions.
- Makes business data more accessible to non-technical users.
- Provides a natural language interface to business metrics.
- Combines traditional BI with generative AI capabilities.

### Security Controls

- Restricted PostgreSQL database role.
- Explicit read-only transactions.
- SQL statement validation.
- Table and column restrictions.
- SQL function restrictions.
- Query execution timeouts.
- Result row limits.
- Limited automatic SQL correction.
- Approved aggregate-only AI insight generation.

Business questions are sent to the external Gemini API
for SQL generation. Users should not include confidential
or personal information in their questions.

Only explicitly approved aggregate database results are
eligible for external AI insight generation. Other query
results remain local.

These controls reduce risk but do not constitute a
production-grade security guarantee.

---

## 14. Data Quality and Testing

### Data Quality Results

- 5,000 validated records.
- 100% record retention.
- No missing values.
- No duplicate order identifiers.
- No invalid order dates.
- No sales formula discrepancies above the configured
  tolerance.

### Validation Evidence

![Data Validation](../Screenshots/Data_Validation.png)

### Automated Testing Summary

| Test Suite | Passed |
|---|---:|
| Dataset Validation | 12/12 |
| SQL Validator | 16/16 |
| SQL Executor | 7/7 |
| Aggregate Validator | 4/4 |
| Live LangGraph Workflow | 5/5 |
| SQL Corrector | 10/10 |
| Controlled Workflow Tests | 9/9 |
| Total Reported Checks | 63/63 |

The total includes overlapping checks across different
test suites and is not a measure of complete security
coverage.

### Workflow Testing Evidence

<details>
<summary>View workflow testing screenshots</summary>

![Workflow Tests 1](../Screenshots/Workflow_Tests_01.png)

![Workflow Tests 2](../Screenshots/Workflow_Tests_02.png)

![Workflow Tests 3](../Screenshots/Workflow_Tests_03.png)

![Workflow Tests 4](../Screenshots/Workflow_Tests_04.png)

</details>

---

## 15. Strategic Business Recommendations

| Priority | Focus Area | Proposed Action |
|---|---|---|
| High | Profitability | Evaluate discount effectiveness |
| High | Product Performance | Monitor high-revenue and high-margin products |
| High | Regional Performance | Investigate regional profitability differences |
| Medium | Customer Retention | Analyze customer lifetime value |
| Medium | Sales Performance | Evaluate sales alongside targets and territory |
| Medium | Inventory Planning | Analyze demand and inventory turnover |
| Medium | Forecasting | Develop and validate monthly sales forecasts |
| Ongoing | Business Intelligence | Monitor KPIs through Power BI |
| Ongoing | AI Analytics | Expand supported analytical questions safely |

These recommendations are proposed actions for further
evaluation. Their business impact has not been measured.

---

## 16. Analytical Limitations

- The analysis is limited to the supplied dataset.
- The observation period covers 2022 through 2024.
- Dataset origin and currency have not been confirmed.
- No external industry benchmarks are available.
- Sales revenue alone does not measure product demand.
- Inventory availability and operating expenses are
  not included in the analysis.
- Correlation does not establish causation.
- Historical trends do not guarantee future performance.
- AI-generated SQL may occasionally be incorrect or
  unsupported.
- External AI insight generation is restricted to
  explicitly approved aggregate queries.
- Additional security and deployment testing is required
  before production use.

---

## 17. Future Enhancements

- Sales forecasting using time-series models.
- Customer segmentation using RFM analysis.
- Product-level profitability optimization.
- Discount effectiveness modeling.
- Automated anomaly detection.
- Expanded approved aggregate query coverage.
- Interactive AI Analyst user interface.
- Automated regression testing.
- Additional security and adversarial testing.

---

## 18. Conclusion

This project demonstrates an end-to-end approach to
e-commerce business intelligence by integrating data
cleaning, validation, exploratory analysis, PostgreSQL,
interactive Power BI dashboards, and generative AI.

The analysis identified Technology as the leading
category by sales and profit, West as the highest-revenue
region, Keyboard as the highest-revenue product, and
a negative linear association between discount and profit.

The integration of traditional analytics with a
restricted AI-powered natural language query workflow
demonstrates how business intelligence can be extended
with modern AI capabilities.

The project serves as a portfolio demonstration of
data analytics, business intelligence, database
management, Python development, and AI workflow
engineering.
