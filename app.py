
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import ValidationError

from schemas import CustomerSupportTicket


# Load environment variables
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY is missing from the .env file")

client = genai.Client(api_key=API_KEY)

MAX_ATTEMPTS = 3


def extract_ticket(customer_message: str) -> CustomerSupportTicket:

    repair_instruction = ""

    for attempt in range(1, MAX_ATTEMPTS + 1):

        try:
            print(f"\nAttempt {attempt}/{MAX_ATTEMPTS}")

            prompt = f"""
            Extract a customer support ticket from the message below.

            Rules:
            - Do not invent customer details.
            - If the customer name is unknown, use 'Not provided'.
            - Choose only the allowed sentiment and priority values.
            - Set refund_requested to true only if a refund is requested.
            - Provide a practical recommended action.

            Customer message:
            {customer_message}

            {repair_instruction}
            """

            response = client.models.generate_content(
                model=MODEL,
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    response_schema=CustomerSupportTicket,
                    system_instruction=(
                        "You are an AI customer support ticket extractor. "
                        "Return accurate structured data."
                    )
                )
            )

            raw_output = response.text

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

            repair_instruction = f"""
            Your previous output failed Pydantic validation.

            Previous output:
            {raw_output if 'raw_output' in locals() else 'No output'}

            Validation errors:
            {error}

            Correct these errors and generate valid structured JSON.
            """

        except ValueError as error:

            print(f"Invalid response: {error}")

            if attempt == MAX_ATTEMPTS:
                raise RuntimeError(
                    "Failed to obtain a usable response after 3 attempts."
                ) from error

            repair_instruction = f"""
            Your previous response was invalid:
            {error}

            Please generate a corrected response matching the schema.
            """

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
