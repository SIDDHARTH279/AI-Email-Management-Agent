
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

    # Basic schema validation
    assert analysis.category in [
        "Work", "Personal", "Promotions",
        "Notifications", "Finance", "Other"
    ]

    assert analysis.priority in ["High", "Medium", "Low"]

    assert isinstance(analysis.action_required, bool)
    assert isinstance(analysis.requires_response, bool)
    assert isinstance(analysis.suggested_actions, list)
    assert isinstance(analysis.entities, list)

    print("\nAll structured output checks passed!")


if __name__ == "__main__":
    main()
