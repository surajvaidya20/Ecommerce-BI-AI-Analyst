import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

from sql_validator import validate_sql


# Load environment variables
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


# Initialize Gemini
llm = ChatGoogleGenerativeAI(
    model=os.getenv("GEMINI_MODEL"),
    google_api_key=os.getenv("GOOGLE_API_KEY"),
    max_retries=0
)


# Database schema
database_schema = """
Table: public.sales

Columns:
order_id VARCHAR
order_date DATE
customer_id VARCHAR
city VARCHAR
region VARCHAR
segment VARCHAR
category VARCHAR
product VARCHAR
quantity INTEGER
unit_price NUMERIC
discount NUMERIC
sales NUMERIC
profit NUMERIC
salesperson VARCHAR
year INTEGER
month VARCHAR
month_number INTEGER
quarter INTEGER
"""


# Define prompt template
prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are an expert PostgreSQL business analyst.

        Convert the user's business question into
        a valid PostgreSQL query.

        Database schema:
        {schema}

        Rules:
        1. Always use the fully qualified table name
           public.sales in every SQL query.
           Never use sales without the public schema.
           Use only the provided columns.
        2. Generate only SELECT queries.
        3. Never generate INSERT, UPDATE, DELETE,
           DROP, ALTER or TRUNCATE statements.
        4. Return only SQL without markdown.
        5. Use COUNT(DISTINCT order_id) for total orders.
        6. Calculate profit margin as:
           SUM(profit) * 100.0 /
           NULLIF(SUM(sales), 0)
        7. Include entity names and calculated metrics
           when ranking business entities.
        8. Use meaningful column aliases.
        9. Round displayed profit margins to 2 decimals.
        10. Rank using unrounded profit margins.
        11. Do not use joins, subqueries or CTEs.
        12. Return UNSUPPORTED if the question cannot
            be answered safely using the provided schema.
        13. Correct table reference: FROM public.sales
            Incorrect table reference: FROM sales
        14. Before returning SQL, verify that every table
            reference uses the fully qualified name public.sales.
        """
    ),
    ("human", "{question}")
])


# Create LangChain chain
chain = prompt | llm


# Continuous question loop
print("=" * 50)
print("AI BUSINESS ANALYST - SQL GENERATOR")
print("Type 'exit' to close the application.")
print("=" * 50)

while True:

    question = input("\nEnter your business question: ").strip()

    if question.lower() == "exit":
        print("AI Analyst closed.")
        break

    if not question:
        print("Please enter a valid question.")
        continue

    try:

        # Generate SQL using Gemini
        response = chain.invoke({
            "schema": database_schema,
            "question": question
        })

        generated_sql = response.text.strip()

        print("\nGenerated SQL")
        print("-" * 40)
        print(generated_sql)

        # Validate generated SQL
        is_valid, message = validate_sql(generated_sql)

        print("\nSQL Validation")
        print("-" * 40)

        if is_valid:
            print("Status: ACCEPTED")
            print(f"Reason: {message}")
        else:
            print("Status: REJECTED")
            print(f"Reason: {message}")

    except Exception as e:
        print(f"Error: {e}")