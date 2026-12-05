
# E-commerce Business Intelligence & AI Analyst

An end-to-end sales analytics project using Python,
PostgreSQL, Power BI, LangChain and LangGraph.

I built this project to analyze sales performance and
explore how traditional business intelligence can be
extended with a natural language interface for querying
business data.

The project started with data cleaning, exploratory
analysis and dashboard development. I later extended it
by integrating PostgreSQL and developing an AI analyst
that converts business questions into validated SQL queries.

## Tech Stack

- Python, Pandas, Matplotlib
- PostgreSQL, SQL, Psycopg
- Power BI, DAX
- Google Gemini API
- LangChain, LangGraph
- SQLGlot
- Git, GitHub

## Project Workflow

```mermaid
flowchart TD
    A[Raw Excel Dataset] --> B[Data Cleaning]
    B --> C[Validated Dataset]
    C --> D[Exploratory Data Analysis]
    C --> E[PostgreSQL]
    E --> F[SQL Analysis]
    E --> G[Power BI Dashboard]
    H[Business Question] --> I[AI Analyst]
    I --> J[SQL Generation and Validation]
    J --> K[Read-only SQL Execution]
    K --> E
    K --> L[Query Results]
    L --> M[Approved Aggregate Insights]
```

## Dataset

The project uses a synthetic e-commerce sales dataset
generated using ChatGPT for analytical practice.

- 5,000 sales records
- 14 original columns
- 18 columns after feature engineering
- Data from January 2022 to December 2024
- Four regions and three product categories

The dataset contains information about orders, customers,
products, sales, profit, discounts and sales representatives.

[Original Dataset](Dataset/Sales_Performance_Dataset.xlsx) |
[Validated Dataset](Dataset/Clean_Sales_Performance_Dataset_Validated.csv)

## Data Cleaning and Exploratory Analysis

I used Pandas to standardize column names, validate dates
and numerical values, identify duplicate records and check
the accuracy of sales calculations.

Year, month, month number and quarter were added to support
time-based analysis.

All 5,000 records were retained after validation.

| Data Quality Check | Result |
|---|---:|
| Missing Values | 0 |
| Duplicate Records | 0 |
| Duplicate Order IDs | 0 |
| Invalid Dates | 0 |
| Negative Quantities | 0 |
| Invalid Discounts | 0 |
| Sales Formula Mismatches Above Tolerance | 0 |

![Data Validation](Screenshots/Data_Validation.png)

The exploratory analysis covers regional sales, category
performance, product rankings, monthly sales trends,
customer performance, salesperson performance and the
relationship between discounts and profit.

[Data Cleaning Script](Python/01_Data_Cleaning_Improved.py) |
[EDA Script](Python/02_EDA.py) |
[Data Quality Report](Reports/Data_Quality_Report.txt)

## Power BI Dashboard

The dashboard provides an interactive overview of sales
and profitability across different regions, product
categories and customer segments.

![Power BI Dashboard](Screenshots/Dashboard.png)

### Key Performance Indicators

| Metric | Value |
|---|---:|
| Total Sales | 14,748,807.52 |
| Total Profit | 4,106,535.50 |
| Total Orders | 5,000 |
| Profit Margin | 27.84% |
| Average Order Value | 2,949.76 |

The four primary KPIs were cross-checked against the
Python analysis and PostgreSQL query results.

The dashboard includes monthly sales trends, regional
performance, top products, customer segment distribution
and category-level sales.

Year, region and category slicers allow users to explore
different sections of the dataset.

[Power BI Dashboard File](PowerBI/Sales_Performance_Dashboard.pbix)

## Key Findings

- West recorded the highest regional sales at 3,814,333.57.
- East achieved the highest regional profit margin at
  approximately 28.19%.
- Technology was the leading category in both sales
  and total profit.
- Keyboard was the highest-revenue product, generating
  1,364,205.52 in sales.
- September 2024 recorded the highest monthly sales
  at 502,910.36.
- Sales_7 generated the highest sales among the ten
  sales representatives.
- Discount and profit showed a negative Pearson
  correlation of -0.3264.

The discount analysis indicates a negative association
with profit, but does not establish a causal relationship.

These findings are based on synthetic data and are
intended to demonstrate analytical methods rather than
actual commercial performance. No specific currency
has been assumed.

[Detailed Business Insights](Reports/Business_Insights.md)

## PostgreSQL and SQL Analysis

The validated dataset was imported into PostgreSQL to
perform database-level analysis and provide a common
data source for Power BI and the AI Analyst.

Database configuration:

- Database: `sales_performance`
- Schema: `public`
- Table: `sales`

The SQL scripts cover aggregate functions, filtering,
grouping, HAVING clauses, window functions, ranking
and business-oriented practice questions.

[SQL Scripts](SQL/)

Example query used to calculate regional sales:

```sql
SELECT
    region,
    SUM(sales) AS total_sales
FROM public.sales
GROUP BY region
ORDER BY total_sales DESC;
```

## AI Business Analyst

I extended the project with a terminal-based AI analyst
that allows users to query the sales database using
natural language instead of writing SQL manually.

Google Gemini is used for SQL generation, LangChain
handles prompt and model integration, and LangGraph
manages the execution workflow.

SQLGlot is used to validate generated queries before
they reach the database.

![AI Business Analyst](Screenshots/AI_Analyst.png)

### Example Questions

- Which region generates the highest sales?
- What was the total profit in 2023?
- Which are the top five products by sales?
- Which customer segment has the highest profit margin?
- Show monthly sales for 2024.
- What are the overall business KPIs?

### AI Workflow

```mermaid
flowchart TD
    A[Business Question] --> B[Generate SQL]
    B --> C{SQL Valid?}
    C -->|Yes| D[Execute Query]
    C -->|No| E{Correction Permitted?}
    E -->|Yes| F[Correct SQL Once]
    F --> C
    E -->|No| G[Reject Query]
    D --> H[Local Results]
    H --> I{Approved Aggregate?}
    I -->|Yes| J[Generate Business Insight]
    I -->|No| K[Display Local Results]
```

### Implementation

| Module | Purpose |
|---|---|
| `sql_generator.py` | Converts business questions into SQL |
| `sql_validator.py` | Validates SQL statements |
| `sql_corrector.py` | Handles permitted schema corrections |
| `sql_executor.py` | Executes validated queries |
| `aggregate_validator.py` | Verifies approved aggregate queries |
| `insight_generator.py` | Generates business explanations |
| `08_LangGraph_AI_Analyst.py` | Manages the complete workflow |
| `09_Workflow_Tests.py` | Tests workflow behavior |

### Database Safety

One of the main challenges in this project was controlling
the execution of LLM-generated SQL.

Instead of executing generated queries directly, I added
the following restrictions:

- A dedicated database role with restricted privileges.
- Explicit read-only database transactions.
- Single SELECT statement validation.
- Table, column and SQL function restrictions.
- Query execution timeouts.
- A maximum result size of 100 rows.
- One permitted deterministic correction attempt.
- Revalidation of corrected SQL before execution.

Business questions and the database schema are sent to
Gemini for SQL generation. Only explicitly approved
aggregate results are eligible for AI insight generation.

Currently, the overall business KPI query is approved
for external insight generation. Other query results
remain local.

These controls are intended for a portfolio prototype
and are not a substitute for production security testing.

## Testing

The project was tested at the data, SQL and workflow levels.

| Test Suite | Result |
|---|---:|
| Dataset Validation | 12/12 |
| SQL Validator | 16/16 |
| SQL Executor | 7/7 |
| Aggregate Validator | 4/4 |
| Live LangGraph Workflow | 5/5 |
| SQL Corrector | 10/10 |
| Controlled Workflow Tests | 9/9 |
| Total Reported Checks | 63/63 |

The checks include valid query execution, unauthorized
table access, unsafe SQL operations, multiple statements,
unsupported functions and automatic schema correction.

Some checks overlap between test suites. These results
do not represent exhaustive security coverage.

<details>
<summary>Workflow testing screenshots</summary>

![Workflow Tests 1](Screenshots/Workflow_Tests_01.png)

![Workflow Tests 2](Screenshots/Workflow_Tests_02.png)

![Workflow Tests 3](Screenshots/Workflow_Tests_03.png)

![Workflow Tests 4](Screenshots/Workflow_Tests_04.png)

</details>

## Repository Structure

```text
Sales_Performance_Project/
|
|-- AI_Analyst/
|   |-- 01_Database_Connection.py
|   |-- 02_Gemini_Connection.py
|   |-- 03_LangChain_Gemini_Test.py
|   |-- 04_Text_to_SQL.py
|   |-- 06_Validated_Text_to_SQL.py
|   |-- 07_AI_Business_Analyst.py
|   |-- 08_LangGraph_AI_Analyst.py
|   |-- 09_Workflow_Tests.py
|   |-- aggregate_validator.py
|   |-- insight_generator.py
|   |-- sql_corrector.py
|   |-- sql_executor.py
|   |-- sql_generator.py
|   |-- sql_validator.py
|
|-- Dataset/
|   |-- Sales_Performance_Dataset.xlsx
|   |-- Clean_Sales_Performance_Dataset_Validated.csv
|
|-- PowerBI/
|   |-- Sales_Performance_Dashboard.pbix
|
|-- Python/
|   |-- 01_Data_Cleaning_Improved.py
|   |-- 02_EDA.py
|   |-- validate_data.py
|
|-- Reports/
|   |-- Business_Insights.md
|   |-- Data_Quality_Report.txt
|
|-- Screenshots/
|
|-- SQL/
|   |-- 00_Database_Setup.sql
|   |-- 01_Basic_Aggregate_SQL.sql
|   |-- 02_Filtering.sql
|   |-- 03_GroupBy.sql
|   |-- 04_Having.sql
|   |-- 05_Window_Functions.sql
|   |-- 06_Practice_Questions.sql
|   |-- 07_AI_Analyst_Security.sql
|
|-- .env.example
|-- .gitignore
|-- requirements.txt
|-- README.md
```

## Running the Project

The project was developed using Python 3.14.5,
PostgreSQL 18.6 and Power BI Desktop on Windows.

### 1. Clone the repository

```powershell
git clone YOUR_REPOSITORY_URL
cd Sales_Performance_Project
```

Replace `YOUR_REPOSITORY_URL` with the repository URL.

### 2. Set up the Python environment

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pip check
```

### 3. Prepare and analyze the dataset

```powershell
python Python/01_Data_Cleaning_Improved.py
python Python/validate_data.py
python Python/02_EDA.py
```

Close each Matplotlib chart window to continue
to the next analysis.

### 4. Set up PostgreSQL

Open psql from the project root directory.

```powershell
psql -U postgres -h localhost -p 5432 -d postgres
```

If psql is not available in PATH:

```powershell
& "C:\Program Files\PostgreSQL\18\bin\psql.exe" -U postgres -h localhost -p 5432 -d postgres
```

Create the database:

```sql
CREATE DATABASE sales_performance;
```

Connect to the database and create the sales table:

```text
\c sales_performance
\i 'SQL/00_Database_Setup.sql'
```

Import the validated CSV into the empty table:

```text
\copy public.sales FROM 'Dataset/Clean_Sales_Performance_Dataset_Validated.csv' WITH (FORMAT csv, HEADER true, ENCODING 'UTF8');
```

Verify the imported data:

```sql
SELECT COUNT(*) FROM public.sales;
```

Expected result: 5000 records.

Configure the restricted database role:

```text
\i 'SQL/07_AI_Analyst_Security.sql'
\password ai_analyst
```

Review the effective permissions and role attributes
before using the AI Analyst.

Exit psql:

```text
\q
```

### 5. Configure environment variables

```powershell
Copy-Item .env.example .env
```

Update the `.env` file with your credentials:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=sales_performance
DB_USER=ai_analyst
DB_PASSWORD=your_database_password

GOOGLE_API_KEY=your_google_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
```

A Gemini API key can be obtained from
[Google AI Studio](https://aistudio.google.com/).

The project was developed using the free API tier.
Check current model availability and usage limits
before making requests.

Do not commit the `.env` file.

### 6. Test the connections

```powershell
python AI_Analyst/01_Database_Connection.py
python AI_Analyst/02_Gemini_Connection.py
python AI_Analyst/03_LangChain_Gemini_Test.py
```

### 7. Run the AI Analyst

```powershell
python AI_Analyst/08_LangGraph_AI_Analyst.py
```

Enter a business question when prompted.

Type `exit` to close the application.

### 8. Run the workflow tests

```powershell
python AI_Analyst/09_Workflow_Tests.py
```

The controlled workflow tests require PostgreSQL
but do not make Gemini API requests.

### 9. Open the Power BI dashboard

Open `PowerBI/Sales_Performance_Dashboard.pbix`
in Power BI Desktop.

Update the PostgreSQL connection settings and credentials
if you want to refresh the dashboard.

## Challenges and Learnings

During development, I encountered several issues that
required changes to the original implementation.

- Standardizing the dataset without modifying the
  original sales and profit values.
- Maintaining consistent KPI calculations across
  Python, PostgreSQL and Power BI.
- Correcting monthly sales aggregation to preserve
  chronological order across multiple years.
- Handling incorrect SQL generated by the language model.
- Restricting database access without preventing
  supported analytical queries.
- Separating SQL generation, validation, execution
  and insight generation into independent modules.
- Using conditional routing in LangGraph to handle
  unsupported questions and failed validation.

The project helped me understand how data analytics,
database management, business intelligence and LLM
applications can work together within a single system.

## Limitations and Future Improvements

The current implementation supports a restricted set
of analytical SQL queries and uses a terminal interface.

LLM-generated queries may occasionally be incorrect
or unsupported. Model availability and free-tier
limits may also change.

The individual application components were tested in
the development environment, but a complete fresh
installation and full SQL compatibility review are
still pending.

Possible future improvements include:

- A web interface for the AI Analyst.
- Support for more complex analytical questions.
- Additional approved aggregate queries.
- Customer segmentation using RFM analysis.
- Time-series sales forecasting.
- Expanded regression and security testing.
- Automated testing through GitHub Actions.
