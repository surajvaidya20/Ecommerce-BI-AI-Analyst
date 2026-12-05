import os
from pathlib import Path

import psycopg
from dotenv import load_dotenv

# Load database credentials
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

try:
    # Connect to PostgreSQL
    with psycopg.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    ) as conn:

        print("PostgreSQL connection successful!")

        with conn.cursor() as cursor:

            # Execute SQL query
            cursor.execute("""
                SELECT
                    COUNT(DISTINCT order_id),
                    SUM(sales),
                    SUM(profit)
                FROM public.sales;
            """)

            # Retrieve query results
            result = cursor.fetchone()

            print("\nBusiness Summary")
            print("-------------------------")
            print(f"Total Orders: {result[0]}")
            print(f"Total Sales: {result[1]:,.2f}")
            print(f"Total Profit: {result[2]:,.2f}")

except Exception as e:
    print(f"Database connection or query failed: {e}")