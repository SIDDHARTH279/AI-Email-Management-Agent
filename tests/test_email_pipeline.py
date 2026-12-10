from app.ai.pipeline import process_emails


def main():
    print("\nFetching and analyzing emails...\n")

    emails = process_emails(max_results=5)

    successful = [
        email for email in emails
        if email["status"] == "success"
    ]

    failed = [
        email for email in emails
        if email["status"] == "failed"
    ]

    print("\n========== PIPELINE SUMMARY ==========")
    print(f"Total Emails: {len(emails)}")
    print(f"Successful: {len(successful)}")
    print(f"Failed: {len(failed)}")

    for index, email in enumerate(emails, start=1):
        print(f"\n{'=' * 50}")
        print(f"EMAIL {index}")
        print(f"{'=' * 50}")

        print(f"Sender: {email['sender']}")
        print(f"Subject: {email['subject']}")
        print(f"Status: {email['status']}")

        if email["status"] == "success":
            analysis = email["analysis"]

            print(f"Category: {analysis['category']}")
            print(f"Priority: {analysis['priority']}")
            print(f"Summary: {analysis['summary']}")
            print(
                f"Requires Response: "
                f"{analysis['requires_response']}"
            )
        else:
            print(f"Error: {email['error']}")


if __name__ == "__main__":
    main()