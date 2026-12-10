from app.ai.analyzer import analyze_email


def main():
    subject = "Technical Interview Invitation - Python Developer"

    body = """
    Dear Candidate,

    We are pleased to invite you for a technical interview
    for the Python Developer position.

    Interview Date: 12 December 2026
    Interview Time: 10:00 AM

    Please confirm your availability by replying to this email.

    Regards,
    HR Team
    """

    analysis = analyze_email(subject, body)

    print("\n========== EMAIL ANALYSIS ==========\n")
    print(analysis.model_dump_json(indent=4))


if __name__ == "__main__":
    main()