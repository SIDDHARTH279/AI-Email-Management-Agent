
from app.ai.analyzer import analyze_email


TEST_EMAILS = [
    {
        "name": "Payment Reminder",
        "subject": "Invoice Payment Due",
        "body": """
        Your invoice of INR 5,000 is due on 15 December 2026.
        Please complete the payment before the due date.
        """
    },
    {
        "name": "Newsletter",
        "subject": "Weekly Technology Newsletter",
        "body": """
        Here are this week's latest technology updates,
        programming articles and AI industry news.
        Enjoy reading!
        """
    },
    {
        "name": "Job Alert",
        "subject": "Flutter Developer Job Opportunity",
        "body": """
        We have an opening for a Flutter Developer.
        Location: Noida.
        Salary: INR 8,00,000 per annum.
        Applications close on 20 December 2026.
        Apply using our careers portal.
        """
    }
]


def main():
    for email in TEST_EMAILS:
        print("\n" + "=" * 55)
        print(f"TEST: {email['name']}")
        print("=" * 55)

        analysis = analyze_email(
            subject=email["subject"],
            body=email["body"]
        )

        print(analysis.model_dump_json(indent=4))


if __name__ == "__main__":
    main()
