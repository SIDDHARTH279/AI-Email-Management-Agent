
from app.gmail.service import (
    get_gmail_label_id,
    get_gmail_message_labels
)
from app.storage.idempotency import get_connection


def main():
    email_id = "1a26b9d2d7bd73d4"
    action = "organize"

    # 1. Check SQLite record
    with get_connection() as connection:
        record = connection.execute(
            """
            SELECT email_id, action, status, result_json,
                   created_at, updated_at
            FROM email_actions
            WHERE email_id = ? AND action = ?
            """,
            (email_id, action)
        ).fetchone()

    print("\n========== SQLITE STATUS ==========")

    if record:
        print(dict(record))
    else:
        print("No organization record found.")

    # 2. Check Gmail label
    label_id = get_gmail_label_id("AI-Agent/Work")
    applied_labels = get_gmail_message_labels(email_id)

    print("\n========== GMAIL LABEL STATUS ==========")
    print("Expected label ID:", label_id)
    print("Applied label IDs:", applied_labels)

    if label_id and label_id in applied_labels:
        print("\nGmail organization verified!")
    else:
        print("\nGmail organization NOT verified!")


if __name__ == "__main__":
    main()
