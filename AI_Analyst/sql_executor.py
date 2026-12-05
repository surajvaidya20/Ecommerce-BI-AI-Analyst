
import os
from pathlib import Path

import psycopg
import pandas as pd
import sqlglot
from dotenv import load_dotenv

from sql_validator import validate_sql


# Load environment variables
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


# Execution configuration
MAX_ROWS = 100
CONNECTION_TIMEOUT = 5
STATEMENT_TIMEOUT = 5000
LOCK_TIMEOUT = 2000


def execute_sql(query):

    # Validate SQL before connecting to PostgreSQL
    is_valid, message = validate_sql(query)

    if not is_valid:
        return False, message, None

    try:

        # Parse and regenerate the validated SQL
        statement = sqlglot.parse_one(
            query,
            read="postgres"
        )

        safe_sql = statement.sql(
            dialect="postgres",
            comments=False
        )

        # Validate the regenerated SQL
        is_valid, message = validate_sql(safe_sql)

        if not is_valid:
            return False, message, None

        # Ensure the restricted database user is used
        if os.getenv("DB_USER") != "ai_analyst":
            return False, "Restricted database user required.", None

        # Apply an outer result limit
        limited_sql = (
            f"SELECT * FROM ({safe_sql}) AS analyst_result "
            f"LIMIT {MAX_ROWS + 1}"
        )

        # Connect to PostgreSQL
        with psycopg.connect(
            host=os.getenv("DB_HOST"),
            port=os.getenv("DB_PORT"),
            dbname=os.getenv("DB_NAME"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            connect_timeout=CONNECTION_TIMEOUT
        ) as conn:

            # Explicit read-only transaction
            conn.read_only = True

            with conn.cursor() as cursor:

                # Configure execution safeguards
                cursor.execute(
                    f"SET LOCAL statement_timeout = "
                    f"'{STATEMENT_TIMEOUT}ms'"
                )

                cursor.execute(
                    f"SET LOCAL lock_timeout = "
                    f"'{LOCK_TIMEOUT}ms'"
                )

                cursor.execute(
                    "SET LOCAL search_path = pg_catalog"
                )

                # Verify read-only transaction
                cursor.execute("SHOW transaction_read_only")

                if cursor.fetchone()[0] != "on":
                    return False, "Read-only mode required.", None

                # Execute the validated query
                cursor.execute(limited_sql)

                # Extract column names
                columns = [
                    column.name
                    for column in cursor.description
                ]

                # Retrieve query results
                rows = cursor.fetchall()

                # Check whether results were truncated
                truncated = len(rows) > MAX_ROWS

                rows = rows[:MAX_ROWS]

                # Convert results into a Pandas DataFrame
                dataframe = pd.DataFrame(
                    rows,
                    columns=columns
                )

                if truncated:
                    message = (
                        f"Query successful. Results limited "
                        f"to {MAX_ROWS} rows."
                    )
                else:
                    message = (
                        f"Query successful. "
                        f"{len(dataframe)} row(s) returned."
                    )

                return True, message, dataframe

    except psycopg.errors.QueryCanceled:

        return False, "Query execution timed out.", None

    except psycopg.Error as e:

        return False, (
            f"Database error: {type(e).__name__}"
        ), None

    except Exception as e:

        return False, (
            f"Execution error: {type(e).__name__}"
        ), None


# Independent SQL executor testing
if __name__ == "__main__":

    test_queries = [
        (
            "Business Summary",
            """
            SELECT
                COUNT(DISTINCT order_id) AS total_orders,
                SUM(sales) AS total_sales,
                SUM(profit) AS total_profit,
                ROUND(
                    SUM(profit) * 100.0 /
                    NULLIF(SUM(sales), 0), 2
                ) AS profit_margin
            FROM public.sales;
            """,
            True
        ),
        (
            "Total Profit for 2023",
            """
            SELECT SUM(profit) AS total_profit
            FROM public.sales
            WHERE year = 2023;
            """,
            True
        ),
        (
            "Sales by Region",
            """
            SELECT
                region,
                SUM(sales) AS total_sales
            FROM public.sales
            GROUP BY region
            ORDER BY total_sales DESC;
            """,
            True
        ),
        (
            "Top 5 Products",
            """
            SELECT
                product,
                SUM(sales) AS total_sales
            FROM public.sales
            GROUP BY product
            ORDER BY total_sales DESC
            LIMIT 5;
            """,
            True
        ),
        (
            "Result Limit Test",
            """
            SELECT order_id
            FROM public.sales
            ORDER BY order_id;
            """,
            True
        ),
        (
            "Unsafe Delete Query",
            "DELETE FROM public.sales;",
            False
        ),
        (
            "Unauthorized Table",
            "SELECT * FROM public.customers;",
            False
        )
    ]

    passed = 0

    print("=" * 60)
    print("CONTROLLED SQL EXECUTION TEST")
    print("=" * 60)

    for name, query, expected in test_queries:

        print(f"\nTest: {name}")
        print("-" * 60)

        success, message, dataframe = execute_sql(query)

        print(f"Status: {'SUCCESS' if success else 'REJECTED'}")
        print(f"Message: {message}")

        if success and dataframe is not None:

            if name == "Result Limit Test":
                print(f"Returned rows: {len(dataframe)}")
                print(dataframe.head().to_string(index=False))
            else:
                print(dataframe.to_string(index=False))

        test_passed = success == expected

        if name == "Result Limit Test":
            test_passed = (
                test_passed
                and dataframe is not None
                and len(dataframe) == MAX_ROWS
                and "limited" in message.lower()
            )

        if test_passed:
            passed += 1

        print(f"Test result: {'PASS' if test_passed else 'FAIL'}")

    print("\n" + "=" * 60)
    print(f"Tests passed: {passed}/{len(test_queries)}")
