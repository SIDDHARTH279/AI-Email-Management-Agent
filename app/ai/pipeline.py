from app.gmail.service import get_latest_emails
from app.ai.analyzer import analyze_email


def process_emails(max_results: int = 10) -> list[dict]:
    """
    Fetch emails from Gmail and analyze each email using Groq.
    """

    emails = get_latest_emails(max_results=max_results)

    processed_emails = []

    for email in emails:

        analysis = analyze_email(
            subject=email["subject"],
            body=email["body"]
        )

        processed_email = {
            **email,
            "analysis": analysis.model_dump()
        }

        processed_emails.append(processed_email)

    return processed_emails