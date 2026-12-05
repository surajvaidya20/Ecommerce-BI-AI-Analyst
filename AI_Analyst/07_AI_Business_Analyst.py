
from sql_generator import generate_sql
from sql_validator import validate_sql
from sql_executor import execute_sql


def main():

    print("=" * 60)
    print("E-COMMERCE AI BUSINESS ANALYST")
    print("=" * 60)
    print("Ask questions about your sales performance.")
    print("Type 'exit' to close the application.")
    print("=" * 60)

    while True:

        question = input(
            "\nEnter your business question: "
        ).strip()

        if question.lower() == "exit":
            print("\nAI Business Analyst closed.")
            break

        if not question:
            print("Please enter a valid business question.")
            continue

        # Step 1: Generate SQL
        print("\n[1/3] Generating SQL...")

        success, message, generated_sql = generate_sql(
            question
        )

        if not success:
            print(f"Request rejected: {message}")
            continue

        print("\nGenerated SQL")
        print("-" * 60)
        print(generated_sql)

        # Step 2: Validate SQL
        print("\n[2/3] Validating SQL...")

        is_valid, message = validate_sql(
            generated_sql
        )

        if not is_valid:
            print(f"SQL rejected: {message}")
            continue

        print("SQL validation successful.")

        # Step 3: Execute SQL
        print("\n[3/3] Executing SQL...")

        success, message, dataframe = execute_sql(
            generated_sql
        )

        if not success:
            print(f"Execution failed: {message}")
            continue

        # Display business results
        print("\nBUSINESS RESULTS")
        print("=" * 60)

        if dataframe.empty:
            print("No matching records found.")
        else:
            print(dataframe.to_string(index=False))

        print("-" * 60)
        print(message)
        print("=" * 60)


if __name__ == "__main__":
    main()
