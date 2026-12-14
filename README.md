
# Structured Output Validator

A Python project that demonstrates how unstructured customer messages can be converted into structured JSON and validated using Pydantic.

The project simulates AI-generated customer support responses and demonstrates how invalid output is rejected and corrected through a retry mechanism.

## Features

- Defines a structured data schema using Pydantic.
- Validates JSON fields and data types.
- Restricts values using Literal types.
- Rejects unexpected fields.
- Detects invalid model responses.
- Demonstrates a retry and repair workflow.
- Returns validated, typed Python objects.

## Tech Stack

- Python
- Pydantic

## Project Structure

```text
structured-output-validator/
├── app.py
├── schemas.py
├── test_validation.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/Atharva9988/structured-output-validator.git
cd structured-output-validator
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows:

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## Usage

Run the application:

```bash
python app.py
```

Enter a customer message when prompted.

Example:

```text
My name is Rahul. I received a damaged laptop
and want a full refund. I am very disappointed.
```

## Example Output

```json
{
    "customer_name": "Rahul",
    "issue_summary": "Customer received a damaged laptop.",
    "sentiment": "negative",
    "priority": "high",
    "refund_requested": true,
    "recommended_action": "Review the refund request and arrange a replacement or refund."
}
```

## Validation and Retry Mechanism

The application demonstrates a three-attempt validation workflow.

1. A simulated model generates structured JSON.
2. Pydantic validates the generated response.
3. Invalid values and data types are rejected.
4. The application retries after validation failure.
5. Valid data is returned as a CustomerSupportTicket object.

The demonstration intentionally generates invalid data on the first attempt and valid data on the second attempt.

## Running Validation Tests

Execute:

```bash
python test_validation.py
```

The tests verify that:

- Valid structured data is accepted.
- Invalid structured data is rejected.

## Implementation Note

This repository currently uses simulated model responses to demonstrate the validation and retry pipeline.

It does not make live AI API calls. The simulated response generator can be replaced with an actual LLM integration while retaining the Pydantic schema and validation layer.

## Security

No API key is required for the current demonstration.

The `.env` file is excluded from Git using `.gitignore`.

## Author

Atharva Thorve

GitHub: https://github.com/Atharva9988
