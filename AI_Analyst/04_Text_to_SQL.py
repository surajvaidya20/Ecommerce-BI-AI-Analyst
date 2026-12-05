import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

# Load environment variables
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

# Initialize Gemini
llm = ChatGoogleGenerativeAI(
    model=os.getenv("GEMINI_MODEL"),
    google_api_key=os.getenv("GOOGLE_API_KEY"),
    max_retries=0
)

# Define database schema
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

# Create prompt template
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
        1. Use only the provided table and columns.
        2. Generate only SELECT queries.
        3. Never generate INSERT, UPDATE, DELETE,
           DROP, ALTER or TRUNCATE statements.
        4. Return only the SQL query.
        5. Do not include markdown or explanations.
        6. Use COUNT(DISTINCT order_id) for total orders.
        7. Calculate profit margin as:
           SUM(profit) * 100.0 /
           NULLIF(SUM(sales), 0)
        8. If the question cannot be answered using
           the schema, return UNSUPPORTED.
        9. When ranking business entities, include both
           the entity name and its calculated metric.
        10. Use meaningful aliases for calculated columns.
        11. Round profit margin percentages to 2 decimal places.
        """
    ),
    ("human", "{question}")
])

# Create LangChain workflow
chain = prompt | llm

# Get business question
question = input("Enter your business question: ")

try:
    # Generate SQL query
    response = chain.invoke({
        "schema": database_schema,
        "question": question
    })

    generated_sql = response.text.strip()

    print("\nBusiness Question")
    print("-------------------------")
    print(question)

    print("\nGenerated SQL")
    print("-------------------------")
    print(generated_sql)

except Exception as e:
    print(f"SQL generation failed: {e}")