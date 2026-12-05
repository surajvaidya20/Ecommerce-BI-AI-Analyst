
import sqlglot


# Preapproved aggregate queries
APPROVED_QUERIES = [
    """
    SELECT
        SUM(sales) AS total_sales,
        SUM(profit) AS total_profit,
        COUNT(DISTINCT order_id) AS total_orders,
        ROUND(
            SUM(profit) * 100.0 /
            NULLIF(SUM(sales), 0), 2
        ) AS profit_margin
    FROM public.sales;
    """
]


def normalize_sql(query):

    statement = sqlglot.parse_one(
        query,
        read="postgres"
    )

    return statement.sql(
        dialect="postgres",
        comments=False
    )


def verify_aggregate(query):

    try:

        normalized_query = normalize_sql(query)

        for approved_query in APPROVED_QUERIES:

            if normalized_query == normalize_sql(
                approved_query
            ):
                return True, (
                    "Approved aggregate query."
                )

        return False, (
            "Results will remain local because "
            "this query is not preapproved "
            "for external AI insights."
        )

    except Exception:

        return False, (
            "Aggregate verification failed."
        )


if __name__ == "__main__":

    test_queries = [
        (
            "Approved KPI summary",
            APPROVED_QUERIES[0],
            True
        ),
        (
            "Customer records",
            """
            SELECT customer_id
            FROM public.sales;
            """,
            False
        ),
        (
            "Misleading column alias",
            """
            SELECT customer_id AS total_sales
            FROM public.sales;
            """,
            False
        ),
        (
            "Individual sales records",
            """
            SELECT sales AS total_sales
            FROM public.sales;
            """,
            False
        )
    ]

    passed = 0

    print("=" * 60)
    print("AGGREGATE VERIFICATION TEST")
    print("=" * 60)

    for name, query, expected in test_queries:

        approved, message = verify_aggregate(query)

        test_passed = approved == expected

        if test_passed:
            passed += 1

        print(f"\nTest: {name}")
        print(f"Approved: {approved}")
        print(f"Reason: {message}")
        print(
            f"Test result: "
            f"{'PASS' if test_passed else 'FAIL'}"
        )

    print("\n" + "=" * 60)
    print(f"Tests passed: {passed}/{len(test_queries)}")
