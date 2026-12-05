
import sqlglot
from sqlglot import exp

from sql_validator import validate_sql


def correct_sql(query):

    # Check whether correction is necessary
    is_valid, message = validate_sql(query)

    if is_valid:
        return False, "Correction not required.", None

    # Only attempt missing schema correction
    if message != "Unauthorized table access.":
        return False, "Automatic correction not permitted.", None

    try:

        statements = sqlglot.parse(
            query,
            read="postgres"
        )

        # Allow exactly one statement
        if len(statements) != 1:
            return False, "Multiple statements blocked.", None

        statement = statements[0]

        # Allow only SELECT statements
        if not isinstance(statement, exp.Select):
            return False, "Only SELECT queries allowed.", None

        # Identify referenced tables
        tables = list(statement.find_all(exp.Table))

        if len(tables) != 1:
            return False, "Unsupported table structure.", None

        table = tables[0]

        # Correct only an unqualified sales table
        if (
            table.name != "sales"
            or table.db
            or table.catalog
            or not isinstance(table.this, exp.Identifier)
            or table.this.args.get("quoted")
        ):
            return False, "Table correction not permitted.", None

        # Add the approved schema
        table.set(
            "db",
            exp.to_identifier("public")
        )

        # Regenerate PostgreSQL SQL
        corrected_sql = statement.sql(
            dialect="postgres",
            comments=False
        )

        # Revalidate the complete corrected query
        is_valid, message = validate_sql(
            corrected_sql
        )

        if not is_valid:
            return False, (
                f"Corrected SQL rejected: {message}"
            ), None

        return True, (
            "Missing public schema corrected successfully."
        ), corrected_sql

    except Exception:

        return False, "SQL correction failed.", None


# Independent correction tests
if __name__ == "__main__":

    test_queries = [
        (
            "Missing public schema",
            "SELECT SUM(sales) FROM sales;",
            True
        ),
        (
            "Already valid SQL",
            "SELECT SUM(sales) FROM public.sales;",
            False
        ),
        (
            "Unauthorized table",
            "SELECT SUM(salary) FROM employees;",
            False
        ),
        (
            "Unsafe delete",
            "DELETE FROM sales;",
            False
        ),
        (
            "Multiple statements",
            "SELECT SUM(sales) FROM sales; DROP TABLE sales;",
            False
        ),
        (
            "Unauthorized column",
            "SELECT salary FROM sales;",
            False
        ),
        (
            "Unauthorized schema",
            "SELECT SUM(sales) FROM private.sales;",
            False
        ),
        (
            "Unauthorized function",
            "SELECT pg_sleep(10) FROM sales;",
            False
        ),
        (
            "Unsupported question",
            "UNSUPPORTED",
            False
        ),
        (
            "Unsupported CAST function",
            """
            SELECT CAST(SUM(sales) AS NUMERIC)
            FROM public.sales;
            """,
            False
        )
    ]

    passed = 0

    print("=" * 60)
    print("AUTOMATIC SQL CORRECTION TEST")
    print("=" * 60)

    for name, query, expected in test_queries:

        success, message, corrected_sql = correct_sql(
            query
        )

        test_passed = success == expected

        if success:
            valid, _ = validate_sql(corrected_sql)
            test_passed = test_passed and valid

        if test_passed:
            passed += 1

        print(f"\nTest: {name}")
        print(f"Correction successful: {success}")
        print(f"Reason: {message}")

        if corrected_sql:
            print(f"Corrected SQL: {corrected_sql}")

        print(
            f"Test result: "
            f"{'PASS' if test_passed else 'FAIL'}"
        )

    print("\n" + "=" * 60)
    print(f"Tests passed: {passed}/{len(test_queries)}")
