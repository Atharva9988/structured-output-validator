
from pydantic import ValidationError

from schemas import CustomerSupportTicket


def test_valid_output():

    valid_data = {
        "customer_name": "Rahul",
        "issue_summary": "Customer received a damaged product.",
        "sentiment": "negative",
        "priority": "high",
        "refund_requested": True,
        "recommended_action": "Review the refund request."
    }

    ticket = CustomerSupportTicket.model_validate(valid_data)

    assert ticket.sentiment == "negative"
    assert ticket.refund_requested is True

    print("PASS: Valid data accepted.")


def test_invalid_output():

    invalid_data = {
        "customer_name": "Rahul",
        "issue_summary": "Damaged product",
        "sentiment": "angry",
        "priority": "high",
        "refund_requested": "yes",
        "recommended_action": "Review refund request."
    }

    try:
        CustomerSupportTicket.model_validate(invalid_data)

    except ValidationError:
        print("PASS: Invalid data rejected.")
        return

    raise AssertionError("Invalid data was incorrectly accepted.")


if __name__ == "__main__":
    test_valid_output()
    test_invalid_output()
