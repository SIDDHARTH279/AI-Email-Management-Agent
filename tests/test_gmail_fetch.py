
from app.gmail.service import get_latest_emails


def test_fetch_emails():

    emails = get_latest_emails(max_results=10)

    print(f"\nTotal emails fetched: {len(emails)}")

    for index, email in enumerate(emails, start=1):

        print(f"\n{'=' * 50}")
        print(f"Email {index}")
        print(f"From: {email['sender']}")
        print(f"Subject: {email['subject']}")
        print(f"Date: {email['date']}")
        print(f"Body: {email['body'][:300]}")


if __name__ == "__main__":
    test_fetch_emails()
