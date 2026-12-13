
from app.gmail.service import get_latest_emails

def main():
    emails = get_latest_emails(max_results=50)

    print(f"\nTotal emails fetched: {len(emails)}")

    for email in emails:
        print(
            f"ID: {email.get('id')} | "
            f"Subject: {email.get('subject')} | "
            f"From: {email.get('sender')}"
        )

if __name__ == "__main__":
    main()
