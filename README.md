
# Structured Output Validator

An AI-powered customer support ticket extractor that converts unstructured customer messages into structured JSON using OpenAI Structured Outputs and Pydantic validation.

## Features

- Generates structured JSON using OpenAI Structured Outputs.
- Defines a strict schema using Pydantic.
- Validates required fields and data types.
- Rejects invalid data.
- Includes a retry and repair mechanism.
- Returns validated, typed Python objects.

## Tech Stack

- Python
- OpenAI API
- Pydantic
- python-dotenv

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

## Setup Instructions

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

### 5. Configure the API key

Create a `.env` file in the project directory.

Add:

```env
OPENAI_API_KEY=your_api_key
OPENAI_MODEL=gpt-4o-mini
```

Replace the placeholder with your actual OpenAI API key.

### 6. Run the application

```bash
python app.py
```

### 7. Run validation tests

```bash
python test_validation.py
```

## Example Input

"My name is Rahul. I received a damaged product and want a refund. I am very disappointed."

## Expected Output

The application extracts:

- Customer name
- Issue summary
- Sentiment
- Priority
- Refund request status
- Recommended action

The result is returned as validated JSON.

## Validation and Error Handling

Pydantic validates the generated output against the defined schema.

If validation fails, the application sends the validation errors back to the model and requests corrected output.

The application allows a maximum of three attempts. If all attempts fail, it raises an error instead of returning invalid data.

## Security

API keys are stored in `.env`.

The `.env` file is excluded from Git using `.gitignore`.

## Author

Atharva Thorve
