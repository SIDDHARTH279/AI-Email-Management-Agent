from app.gmail.service import get_latest_emails


def main():
    emails = get_latest_emails(max_results=10)

    for index, email in enumerate(emails, start=1):
        print(f"\n--- EMAIL {index} ---")
        print("ID:", email["id"])
        print("Sender:", email["sender"])
        print("Subject:", email["subject"])
        print("Body:", email["body"][:250])


if __name__ == "__main__":
    main()