
from app.gmail.service import (
    get_latest_emails,
    get_gmail_message_labels,
    get_gmail_label_id
)
from app.agent.executor import execute_actions


def main():

    target_email_id = "1a26b9d2d7bd73d4"

    emails = get_latest_emails(max_results=30)

    email = next(
        (item for item in emails if item["id"] == target_email_id),
        None
    )

    if email is None:
        raise ValueError("Test email not found.")

    # Use the known category for this integration test.
    state = {
        "email": email,
        "analysis": {
            "category": "Work"
        },
        "planned_actions": ["organize"]
    }

    print("\n========== REAL ORGANIZATION TEST ==========\n")

    result = execute_actions(state)

    print("Execution result:", result["execution_results"])

    assert result["execution_results"]["organize"]["status"] == "success"

    # Verify directly through Gmail API.
    label_id = get_gmail_label_id("AI-Agent/Work")
    applied_labels = get_gmail_message_labels(target_email_id)

    print("\nApplied label IDs:", applied_labels)

    assert label_id in applied_labels

    print("\nReal Gmail organization test passed!")


if __name__ == "__main__":
    main()
