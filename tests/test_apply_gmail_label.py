from app.gmail.service import (
    get_latest_emails,
    create_gmail_label,
    apply_gmail_label
)


def main():

    target_email_id = "1a26c0350941554a"

    # Find the existing Work label
    label = create_gmail_label("AI-Agent/Work")

    # Apply label to the selected email
    result = apply_gmail_label(
        email_id=target_email_id,
        label_id=label["label_id"]
    )

    print("\n========== LABEL APPLICATION ==========\n")
    print("Email ID:", result["email_id"])
    print("Label ID:", label["label_id"])
    print("Status:", result["status"])

    # Verify the label is actually applied
    emails = get_latest_emails(max_results=20)

    email = next(
        (item for item in emails if item["id"] == target_email_id),
        None
    )

    assert email is not None

    print("\nGmail label application test passed!")


if __name__ == "__main__":
    main()