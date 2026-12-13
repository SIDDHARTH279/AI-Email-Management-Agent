from app.gmail.service import get_latest_emails


def main():
    emails = get_latest_emails(max_results=1)

    if not emails:
        print("No emails found in inbox.")
        return

    email = emails[0]

    required_fields = [
        "id",
        "sender",
        "subject",
        "body",
        "thread_id"
    ]

    print("\n========== EMAIL FIELD CHECK ==========\n")

    for field in required_fields:
        value = email.get(field)

        if value:
            print(f" {field}: PRESENT")
        else:
            print(f" {field}: MISSING")

    print("\n========== EMAIL SAMPLE ==========\n")

    print("Email ID:", email.get("id"))
    print("Sender:", email.get("sender"))
    print("Subject:", email.get("subject"))
    print("Thread ID:", email.get("thread_id"))
    print("Body preview:", email.get("body", "")[:200])


if __name__ == "__main__":
    main()