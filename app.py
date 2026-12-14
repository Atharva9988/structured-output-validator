
import os

from dotenv import load_dotenv
from openai import OpenAI
from pydantic import ValidationError

from schemas import CustomerSupportTicket


# Load environment variables
load_dotenv()

API_KEY = os.getenv("OPENAI_API_KEY")
MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

if not API_KEY:
    raise ValueError("OPENAI_API_KEY is missing from the .env file")

client = OpenAI(api_key=API_KEY)

MAX_ATTEMPTS = 3


def extract_ticket(customer_message: str) -> CustomerSupportTicket:

    messages = [
        {
            "role": "system",
            "content": """
            You are an AI customer support ticket extractor.

            Extract information from the customer's message.

            Rules:
            - Do not invent customer details.
            - If the customer name is unknown, use 'Not provided'.
            - Choose only the allowed sentiment and priority values.
            - Set refund_requested to true only if a refund is requested.
            - Provide a practical recommended action.
            - Return data matching the supplied JSON schema.
            """
        },
        {
            "role": "user",
            "content": customer_message
        }
    ]

    for attempt in range(1, MAX_ATTEMPTS + 1):

        raw_output = None

        try:
            print(f"\nAttempt {attempt}/{MAX_ATTEMPTS}")

            response = client.chat.completions.create(
                model=MODEL,
                messages=messages,
                response_format={
                    "type": "json_schema",
                    "json_schema": {
                        "name": "customer_support_ticket",
                        "strict": True,
                        "schema": CustomerSupportTicket.model_json_schema()
                    }
                }
            )

            message = response.choices[0].message

            if message.refusal:
                raise RuntimeError(
                    f"Model refused the request: {message.refusal}"
                )

            raw_output = message.content

            if not raw_output:
                raise ValueError("The model returned an empty response.")

            # Validate the generated JSON using Pydantic
            ticket = CustomerSupportTicket.model_validate_json(raw_output)

            print("Validation successful!")

            return ticket

        except ValidationError as error:

            print("Validation failed. Preparing repair attempt...")

            if attempt == MAX_ATTEMPTS:
                raise RuntimeError(
                    "Could not obtain valid structured output after 3 attempts."
                ) from error

            # Send invalid output and validation errors back to the model
            messages.append({
                "role": "assistant",
                "content": raw_output or "Invalid or empty output."
            })

            messages.append({
                "role": "user",
                "content": (
                    "Your previous output failed Pydantic validation.\n"
                    f"Validation errors: {error}\n"
                    "Please correct the output and return valid JSON "
                    "matching the required schema."
                )
            })

        except ValueError as error:

            print(f"Invalid response: {error}")

            if attempt == MAX_ATTEMPTS:
                raise RuntimeError(
                    "Failed to obtain a usable response after 3 attempts."
                ) from error

            messages.append({
                "role": "user",
                "content": (
                    f"The previous response was invalid: {error}. "
                    "Please return a corrected response matching "
                    "the required schema."
                )
            })

    raise RuntimeError("Structured output generation failed.")


def main():

    print("=" * 50)
    print("AI CUSTOMER SUPPORT TICKET EXTRACTOR")
    print("=" * 50)

    customer_message = input("\nEnter customer message: ").strip()

    if not customer_message:
        print("Please enter a valid customer message.")
        return

    try:
        ticket = extract_ticket(customer_message)

        print("\n----- VALIDATED TICKET -----")

        print(ticket.model_dump_json(indent=4))

        print("\nReturned Python type:", type(ticket).__name__)

    except Exception as error:
        print(f"\nError: {error}")


if __name__ == "__main__":
    main()
