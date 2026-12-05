
from typing import TypedDict, Optional

import pandas as pd

from langgraph.graph import StateGraph, START, END

from sql_generator import generate_sql
from sql_validator import validate_sql
from sql_executor import execute_sql
from sql_corrector import correct_sql
from aggregate_validator import verify_aggregate
from insight_generator import generate_insight


# ==========================================
# Configuration
# ==========================================

MAX_CORRECTION_ATTEMPTS = 1


# ==========================================
# 1. Define workflow state
# ==========================================

class AnalystState(TypedDict):

    question: str
    generated_sql: str
    sql_valid: bool
    execution_success: bool
    dataframe: Optional[pd.DataFrame]
    aggregate_verified: bool
    results_limited: bool
    correction_attempts: int
    correction_success: bool
    insight: str
    error: str
    message: str


# ==========================================
# 2. SQL generation node
# ==========================================

def generate_sql_node(state: AnalystState):

    print("\n[1/6] Generating SQL...")

    success, message, query = generate_sql(
        state["question"]
    )

    if not success:
        return {
            "error": message
        }

    print("\nGenerated SQL")
    print("-" * 65)
    print(query)

    return {
        "generated_sql": query,
        "error": ""
    }


# ==========================================
# 3. SQL validation node
# ==========================================

def validate_sql_node(state: AnalystState):

    print("\n[2/6] Validating SQL...")

    is_valid, message = validate_sql(
        state["generated_sql"]
    )

    if not is_valid:

        print(f"SQL validation failed: {message}")

        return {
            "sql_valid": False,
            "error": message
        }

    print("SQL validation successful.")

    return {
        "sql_valid": True,
        "error": ""
    }


# ==========================================
# 4. Automatic SQL correction node
# ==========================================

def correct_sql_node(state: AnalystState):

    print("\n[3/6] Attempting automatic SQL correction...")

    attempts = state["correction_attempts"] + 1

    success, message, corrected_query = correct_sql(
        state["generated_sql"]
    )

    print(message)

    if not success:

        return {
            "correction_attempts": attempts,
            "correction_success": False,
            "error": message
        }

    print("\nCorrected SQL")
    print("-" * 65)
    print(corrected_query)

    return {
        "generated_sql": corrected_query,
        "correction_attempts": attempts,
        "correction_success": True,
        "sql_valid": False,
        "error": ""
    }


# ==========================================
# 5. SQL execution node
# ==========================================

def execute_sql_node(state: AnalystState):

    print("\n[4/6] Executing SQL...")

    success, message, dataframe = execute_sql(
        state["generated_sql"]
    )

    if not success:

        return {
            "execution_success": False,
            "error": message
        }

    print(message)

    return {
        "execution_success": True,
        "dataframe": dataframe,
        "results_limited": "limited" in message.lower(),
        "message": message,
        "error": ""
    }


# ==========================================
# 6. Aggregate verification node
# ==========================================

def verify_aggregate_node(state: AnalystState):

    print("\n[5/6] Verifying aggregate results...")

    approved, message = verify_aggregate(
        state["generated_sql"]
    )

    dataframe = state["dataframe"]

    expected_columns = {
        "total_sales",
        "total_profit",
        "total_orders",
        "profit_margin"
    }

    if approved:

        approved = (
            dataframe is not None
            and len(dataframe) == 1
            and set(dataframe.columns) == expected_columns
            and not state["results_limited"]
        )

        if not approved:

            message = (
                "Unexpected result structure. "
                "AI insights skipped."
            )

    print(message)

    return {
        "aggregate_verified": approved
    }


# ==========================================
# 7. AI insight generation node
# ==========================================

def generate_insight_node(state: AnalystState):

    print("\n[6/6] Generating AI insights...")

    approved_question = (
        "What are the total sales, total profit, "
        "total orders and profit margin? "
        "Do not describe performance as healthy, "
        "strong or weak without comparative data "
        "or benchmarks."
    )

    success, message, insight = generate_insight(
        approved_question,
        state["dataframe"],
        results_limited=state["results_limited"],
        aggregate_verified=state["aggregate_verified"]
    )

    if not success:

        print(message)

        return {
            "insight": (
                "AI insight unavailable. "
                "Verified database results "
                "are displayed below."
            )
        }

    return {
        "insight": insight
    }


# ==========================================
# 8. Conditional routing functions
# ==========================================

def route_after_generation(state: AnalystState):

    if state["error"]:
        return "stop"

    return "validate"


def route_after_validation(state: AnalystState):

    if state["sql_valid"]:
        return "execute"

    # Only attempt the approved correction category
    if (
        state["error"] == "Unauthorized table access."
        and state["correction_attempts"]
        < MAX_CORRECTION_ATTEMPTS
    ):
        return "correct"

    return "stop"


def route_after_correction(state: AnalystState):

    if state["correction_success"]:
        return "validate"

    return "stop"


def route_after_execution(state: AnalystState):

    if state["execution_success"]:
        return "verify"

    return "stop"


def route_after_verification(state: AnalystState):

    if state["aggregate_verified"]:
        return "insight"

    return "finish"


# ==========================================
# 9. Build LangGraph workflow
# ==========================================

workflow = StateGraph(AnalystState)


# Register workflow nodes

workflow.add_node(
    "generate_sql",
    generate_sql_node
)

workflow.add_node(
    "validate_sql",
    validate_sql_node
)

workflow.add_node(
    "correct_sql",
    correct_sql_node
)

workflow.add_node(
    "execute_sql",
    execute_sql_node
)

workflow.add_node(
    "verify_aggregate",
    verify_aggregate_node
)

workflow.add_node(
    "generate_insight",
    generate_insight_node
)


# Define entry point

workflow.add_edge(
    START,
    "generate_sql"
)


# Define conditional edges

workflow.add_conditional_edges(
    "generate_sql",
    route_after_generation,
    {
        "validate": "validate_sql",
        "stop": END
    }
)

workflow.add_conditional_edges(
    "validate_sql",
    route_after_validation,
    {
        "execute": "execute_sql",
        "correct": "correct_sql",
        "stop": END
    }
)

workflow.add_conditional_edges(
    "correct_sql",
    route_after_correction,
    {
        "validate": "validate_sql",
        "stop": END
    }
)

workflow.add_conditional_edges(
    "execute_sql",
    route_after_execution,
    {
        "verify": "verify_aggregate",
        "stop": END
    }
)

workflow.add_conditional_edges(
    "verify_aggregate",
    route_after_verification,
    {
        "insight": "generate_insight",
        "finish": END
    }
)

workflow.add_edge(
    "generate_insight",
    END
)


# Compile workflow

app = workflow.compile()


# ==========================================
# 10. Initialize workflow state
# ==========================================

def create_initial_state(question):

    return {
        "question": question,
        "generated_sql": "",
        "sql_valid": False,
        "execution_success": False,
        "dataframe": None,
        "aggregate_verified": False,
        "results_limited": False,
        "correction_attempts": 0,
        "correction_success": False,
        "insight": "",
        "error": "",
        "message": ""
    }


# ==========================================
# 11. Main application
# ==========================================

def main():

    print("=" * 65)
    print("E-COMMERCE AI BUSINESS ANALYST - LANGGRAPH")
    print("=" * 65)
    print("Automatic SQL correction enabled.")
    print("Maximum correction attempts: 1")
    print("Ask questions about your sales performance.")
    print("Type 'exit' to close the application.")
    print("=" * 65)

    while True:

        question = input(
            "\nEnter your business question: "
        ).strip()

        if question.lower() == "exit":

            print("\nAI Business Analyst closed.")
            break

        if not question:

            print("Please enter a valid question.")
            continue

        initial_state = create_initial_state(
            question
        )

        try:

            result = app.invoke(
                initial_state,
                config={
                    "recursion_limit": 15
                }
            )

            if result["error"]:

                print("\nREQUEST STOPPED")
                print("-" * 65)
                print(result["error"])

                print(
                    "Correction attempts:",
                    result["correction_attempts"]
                )

                continue

            print("\nBUSINESS RESULTS")
            print("=" * 65)

            dataframe = result["dataframe"]

            if dataframe is None or dataframe.empty:

                print("No matching records found.")

            else:

                print(
                    dataframe.to_string(index=False)
                )

            print("-" * 65)
            print(result["message"])

            if result["insight"]:

                print("\nAI BUSINESS INSIGHTS")
                print("=" * 65)
                print(result["insight"])

            else:

                print(
                    "\nAI insights skipped. "
                    "Results displayed locally only."
                )

            print("\nWORKFLOW SUMMARY")
            print("-" * 65)

            print(
                "SQL validation:",
                "PASSED" if result["sql_valid"]
                else "FAILED"
            )

            print(
                "Database execution:",
                "SUCCESS" if result["execution_success"]
                else "FAILED"
            )

            print(
                "Correction attempts:",
                result["correction_attempts"]
            )

            print(
                "Aggregate approved:",
                result["aggregate_verified"]
            )

            print("=" * 65)

        except Exception as e:

            print(
                f"Workflow error: "
                f"{type(e).__name__}"
            )


if __name__ == "__main__":
    main()
