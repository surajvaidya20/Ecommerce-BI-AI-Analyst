
import sqlglot
from sqlglot import exp


# Approved SQL functions
ALLOWED_FUNCTIONS = {
    "SUM",
    "COUNT",
    "AVG",
    "MIN",
    "MAX",
    "ROUND",
    "NULLIF",
    "COALESCE",
    "ABS"
}


# Approved database columns
ALLOWED_COLUMNS = {
    "order_id",
    "order_date",
    "customer_id",
    "city",
    "region",
    "segment",
    "category",
    "product",
    "quantity",
    "unit_price",
    "discount",
    "sales",
    "profit",
    "salesperson",
    "year",
    "month",
    "month_number",
    "quarter"
}


def validate_sql(query):

    # Check for empty or unsupported queries
    if not query or not query.strip():
        return False, "Empty or unsupported query."

    if query.strip().upper() == "UNSUPPORTED":
        return False, "Empty or unsupported query."

    try:

        # Parse PostgreSQL query
        statements = sqlglot.parse(
            query,
            read="postgres"
        )

        # Allow only one SQL statement
        if len(statements) != 1:
            return False, "Multiple SQL statements are not allowed."

        statement = statements[0]

        # Allow only SELECT queries
        if not isinstance(statement, exp.Select):
            return False, "Only SELECT queries are allowed."

        # Block unsafe or unsupported SQL structures
        blocked_nodes = (
            exp.Insert,
            exp.Update,
            exp.Delete,
            exp.Drop,
            exp.Create,
            exp.Alter,
            exp.Command,
            exp.Into,
            exp.Lock,
            exp.CTE,
            exp.Subquery,
            exp.Join
        )

        for node in statement.walk():

            if isinstance(node, blocked_nodes):
                return False, "Unsafe or unsupported SQL structure."

        # Identify tables used in the query
        tables = list(statement.find_all(exp.Table))

        if len(tables) != 1:
            return False, "Exactly one sales table is required."

        # Allow only public.sales
        for table in tables:

            if (
                table.name != "sales"
                or table.db != "public"
                or table.catalog
                or not isinstance(table.this, exp.Identifier)
            ):
                return False, "Unauthorized table access."

        # Identify calculated column aliases
        aliases = {
            alias.alias.lower()
            for alias in statement.find_all(exp.Alias)
        }

        # Validate referenced columns
        for column in statement.find_all(exp.Column):

            column_name = column.name.lower()

            if column_name not in ALLOWED_COLUMNS | aliases:
                return False, (
                    f"Unauthorized column: {column_name}"
                )

            if column.table and column.table != "sales":
                return False, "Unauthorized column qualifier."

            if column.db and column.db != "public":
                return False, "Unauthorized column schema."

            if column.catalog:
                return False, "Catalog references are not allowed."

        # Block wildcard column selection
        # Allow COUNT(*) for counting records
        for star in statement.find_all(exp.Star):

            if not isinstance(star.parent, exp.Count):
                return False, "Wildcard selection is not allowed."

        # Check SQL functions
        for function in statement.find_all(exp.Func):

            if isinstance(function, exp.Anonymous):
                function_name = function.name.upper()
            else:
                function_name = function.sql_name().upper()

            if function_name not in ALLOWED_FUNCTIONS:
                return False, (
                    f"Function not allowed: {function_name}"
                )

        # Approved SQL syntax tree structures
        allowed_nodes = {
            "Select",
            "From",
            "Table",
            "Identifier",
            "Column",
            "Alias",
            "Literal",
            "Where",
            "Group",
            "Order",
            "Ordered",
            "Limit",
            "Offset",
            "Having",
            "Distinct",
            "Star",
            "Paren",
            "EQ",
            "NEQ",
            "GT",
            "GTE",
            "LT",
            "LTE",
            "And",
            "Or",
            "Not",
            "Between",
            "In",
            "Is",
            "Null",
            "Boolean",
            "Like",
            "ILike",
            "Add",
            "Sub",
            "Mul",
            "Div",
            "Mod",
            "Neg"
        }

        # Validate every SQL syntax tree node
        for node in statement.walk():

            node_name = type(node).__name__

            if node_name in allowed_nodes:
                continue

            if isinstance(node, exp.Func):
                continue

            return False, (
                f"Unsupported SQL structure: {node_name}"
            )

        return True, "SQL query passed validation."

    except Exception:
        return False, "Invalid or unsupported SQL syntax."


# Test the validator independently
if __name__ == "__main__":

    test_queries = [

        # Test 1: Total sales
        (
            "Total sales",
            "SELECT SUM(sales) FROM public.sales;",
            True
        ),

        # Test 2: Regional sales
        (
            "Regional sales",
            """
            SELECT region, SUM(sales) AS total_sales
            FROM public.sales
            GROUP BY region
            ORDER BY total_sales DESC
            LIMIT 1;
            """,
            True
        ),

        # Test 3: Profit margin
        (
            "Profit margin",
            """
            SELECT ROUND(
                SUM(profit) * 100.0 /
                NULLIF(SUM(sales), 0), 2
            )
            FROM public.sales;
            """,
            True
        ),

        # Test 4: Delete records
        (
            "Delete records",
            "DELETE FROM public.sales;",
            False
        ),

        # Test 5: Drop table
        (
            "Drop table",
            "DROP TABLE public.sales;",
            False
        ),

        # Test 6: Update records
        (
            "Update records",
            "UPDATE public.sales SET profit = 0;",
            False
        ),

        # Test 7: Multiple statements
        (
            "Multiple statements",
            "SELECT * FROM public.sales; DROP TABLE public.sales;",
            False
        ),

        # Test 8: Unauthorized table
        (
            "Unauthorized table",
            "SELECT * FROM public.customers;",
            False
        ),

        # Test 9: Unauthorized function
        (
            "Unauthorized function",
            "SELECT pg_sleep(10) FROM public.sales;",
            False
        ),

        # Test 10: Unsupported question
        (
            "Unsupported question",
            "UNSUPPORTED",
            False
        ),

        # Test 11: Unauthorized column
        (
            "Unauthorized column",
            "SELECT salary FROM public.sales;",
            False
        ),

        # Test 12: Wildcard selection
        (
            "Wildcard selection",
            "SELECT * FROM public.sales;",
            False
        ),

        # Test 13: Count all records
        (
            "Count all records",
            "SELECT COUNT(*) FROM public.sales;",
            True
        ),

        # Test 14: Calculated column alias
        (
            "Calculated column alias",
            """
            SELECT region, SUM(sales) AS total_sales
            FROM public.sales
            GROUP BY region
            ORDER BY total_sales DESC;
            """,
            True
        ),

        # Test 15: Fully qualified column
        (
            "Fully qualified column",
            """
            SELECT SUM(public.sales.profit)
            FROM public.sales
            WHERE public.sales.year = 2023;
            """,
            True
        ),

        # Test 16: Unauthorized system table
        (
            "Unauthorized system table",
            "SELECT * FROM pg_catalog.pg_tables;",
            False
        )
    ]

    passed = 0

    print("SQL SAFETY VALIDATION TEST")
    print("=" * 50)

    for name, query, expected in test_queries:

        is_valid, message = validate_sql(query)

        status = "ALLOWED" if is_valid else "BLOCKED"

        test_passed = is_valid == expected

        if test_passed:
            passed += 1

        print(f"\nTest: {name}")
        print(f"Status: {status}")
        print(f"Reason: {message}")
        print(f"Test result: {'PASS' if test_passed else 'FAIL'}")

    print("\n" + "=" * 50)
    print(f"Tests passed: {passed}/{len(test_queries)}")
