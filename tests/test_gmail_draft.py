
from app.gmail.service import create_gmail_draft


def main():
    """
Manual Gmail integration test.

WARNING:
This test creates a real draft in Gmail.
It does not send the email.
"""

    result = create_gmail_draft(
        recipient="st472422@gmail.com",
        subject="AI Email Agent - Draft Test",
        body="""
        Hello,

        This is a test draft created by my AI Email Management Agent.

        The agent successfully created this draft using the Gmail API.

        Regards,
        AI Email Agent
        """
    )

    print("\n========== GMAIL DRAFT CREATED ==========\n")

    print("Draft ID:", result["draft_id"])
    print("Message ID:", result["message_id"])
    print("Status:", result["status"])

    assert result["status"] == "created"
    assert result["draft_id"]

    print("\nGmail draft test passed!")


if __name__ == "__main__":
    main()
