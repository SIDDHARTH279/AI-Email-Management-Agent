from app.ai.pipeline import process_emails


def main():
    print("\nFetching and analyzing emails...\n")

    emails = process_emails(max_results=2)

    print(f"Successfully processed {len(emails)} emails.")

    for index, email in enumerate(emails, start=1):
        analysis = email["analysis"]

        print(f"\n{'=' * 50}")
        print(f"EMAIL {index}")
        print(f"{'=' * 50}")

        print(f"Sender: {email['sender']}")
        print(f"Subject: {email['subject']}")
        print(f"Category: {analysis['category']}")
        print(f"Priority: {analysis['priority']}")
        print(f"Summary: {analysis['summary']}")
        print(f"Requires Response: {analysis['requires_response']}")


if __name__ == "__main__":
    main()