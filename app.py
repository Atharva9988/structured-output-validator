
import json

from pydantic import ValidationError

from schemas import CustomerSupportTicket


MAX_ATTEMPTS = 3


# Simulated AI responses for demonstration
def generate_model_response(attempt: int) -> str:

    responses = [
        {
            "customer_name": "Rahul",
            "issue_summary": "Damaged laptop received.",
            "sentiment": "angry",
            "priority": "high",
            "refund_requested": "yes",
            "recommended_action": "Review the refund request."
        },
        {
            "customer_name": "Rahul",
            "issue_summary": "Customer received a damaged laptop.",
            "sentiment": "negative",
            "priority": "high",
            "refund_requested": True,
            "recommended_action": "Review the refund request and arrange a replacement or refund."
        }
    ]

    # Simulate invalid output on first attempt
    # Return corrected output on subsequent attempts
    response = responses[min(attempt - 1, len(responses) - 1)]

    return json.dumps(response)


def extract_ticket(customer_message: str) -> CustomerSupportTicket:

    for attempt in range(1, MAX_ATTEMPTS + 1):

        print(f"\nAttempt {attempt}/{MAX_ATTEMPTS}")

        try:

            # Simulate receiving output from an AI model
            raw_output = generate_model_response(attempt)

            print("Model output received.")

            # Validate JSON using Pydantic
            ticket = CustomerSupportTicket.model_validate_json(
                raw_output
            )

            print("Validation successful!")

            return ticket

        except ValidationError as error:

            print("Validation failed!")

            print("\nValidation errors:")
            print(error)

            if attempt == MAX_ATTEMPTS:

                raise RuntimeError(
                    "Could not obtain valid output after 3 attempts."
                ) from error

            print("\nRetrying with validation feedback...")

    raise RuntimeError("Structured output generation failed.")


def main():

    print("=" * 50)
    print("AI CUSTOMER SUPPORT TICKET EXTRACTOR")
    print("=" * 50)

    customer_message = input(
        "\nEnter customer message: "
    ).strip()

    if not customer_message:

        print("Please enter a valid customer message.")
        return

    try:

        ticket = extract_ticket(customer_message)

        print("\n----- VALIDATED TICKET -----")

        print(ticket.model_dump_json(indent=4))

        print(
            "\nReturned Python type:",
            type(ticket).__name__
        )

    except Exception as error:

        print(f"\nError: {error}")


if __name__ == "__main__":
    main()
