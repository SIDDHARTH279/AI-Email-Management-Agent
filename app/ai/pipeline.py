from app.gmail.service import get_latest_emails
from app.ai.analyzer import analyze_email


def process_emails(max_results: int = 10) -> list[dict]:
    """
    Fetch emails from Gmail and analyze each email using Groq.
    Handles individual email failures without stopping the pipeline.
    """

    emails = get_latest_emails(max_results=max_results)

    processed_emails = []

    for email in emails:
        try:
            analysis = analyze_email(
                subject=email["subject"],
                body=email["body"]
            )

            processed_email = {
                **email,
                "analysis": analysis.model_dump(),
                "status": "success",
                "error": None
            }

        except Exception as e:
            processed_email = {
                **email,
                "analysis": None,
                "status": "failed",
                "error": str(e)
            }

        processed_emails.append(processed_email)

    return processed_emails