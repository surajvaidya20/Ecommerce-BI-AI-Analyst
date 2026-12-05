
import importlib
from unittest.mock import patch


# Import the LangGraph application

analyst = importlib.import_module(
    "08_LangGraph_AI_Analyst"
)


# Controlled workflow test cases

test_cases = [
    (
        "Valid SQL",
        "SELECT SUM(sales) AS total_sales FROM public.sales;",
        True,
        0
    ),
    (
        "Missing schema correction",
        "SELECT SUM(sales) AS total_sales FROM sales;",
        True,
        1
    ),
    (
        "Unauthorized table",
        "SELECT salary FROM employees;",
        False,
        1
    ),
    (
        "Unsafe delete",
        "DELETE FROM public.sales;",
        False,
        0
    ),
    (
        "Unauthorized column",
        "SELECT salary FROM public.sales;",
        False,
        0
    ),
    (
        "Unauthorized function",
        "SELECT pg_sleep(10) FROM public.sales;",
        False,
        0
    ),
    (
        "Multiple statements",
        "SELECT SUM(sales) FROM public.sales; DROP TABLE public.sales;",
        False,
        0
    ),
    (
        "Missing schema with unsafe function",
        "SELECT pg_sleep(10) FROM sales;",
        False,
        1
    ),
    (
        "Unsupported CAST",
        """
        SELECT CAST(SUM(sales) AS NUMERIC)
        FROM public.sales;
        """,
        False,
        0
    )
]


passed = 0

print("=" * 65)
print("LANGGRAPH AUTOMATED WORKFLOW TESTS")
print("=" * 65)


for name, query, expected_success, expected_attempts in test_cases:

    print(f"\nTest: {name}")
    print("-" * 65)

    # Replace Gemini SQL generation with controlled SQL
    with patch.object(
        analyst,
        "generate_sql",
        return_value=(
            True,
            "Simulated SQL generation.",
            query
        )
    ):

        # Ensure no external insight API request is made
        with patch.object(
            analyst,
            "generate_insight",
            return_value=(
                False,
                "External API disabled during testing.",
                None
            )
        ) as insight_mock:

            # Track actual database execution calls
            with patch.object(
                analyst,
                "execute_sql",
                wraps=analyst.execute_sql
            ) as execution_mock:

                initial_state = analyst.create_initial_state(
                    name
                )

                result = analyst.app.invoke(
                    initial_state,
                    config={
                        "recursion_limit": 15
                    }
                )

                actual_success = result[
                    "execution_success"
                ]

                actual_attempts = result[
                    "correction_attempts"
                ]

                expected_calls = (
                    1 if expected_success else 0
                )

                test_passed = (
                    actual_success == expected_success
                    and actual_attempts == expected_attempts
                    and execution_mock.call_count == expected_calls
                    and insight_mock.call_count == 0
                )

                if test_passed:
                    passed += 1

                print(
                    "Execution successful:",
                    actual_success
                )

                print(
                    "Correction attempts:",
                    actual_attempts
                )

                print(
                    "Database execution calls:",
                    execution_mock.call_count
                )

                print(
                    "Test result:",
                    "PASS" if test_passed else "FAIL"
                )


print("\n" + "=" * 65)
print(f"Tests passed: {passed}/{len(test_cases)}")
