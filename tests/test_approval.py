
from langgraph.types import Command
from app.agent.graph import build_email_agent
from unittest.mock import patch


def main():

    agent = build_email_agent()

    initial_state = {
        "email": {
            "sender": "interviewer@example.com",
            "subject": "Technical Interview Invitation",
            "body": """
            Your Python Developer interview is scheduled
            for 12 December 2026 at 10:00 AM.
            Please confirm your availability.
            """
        },
        "analysis": {},
        "planned_actions": [],
        "approved_actions": [],
        "approval_required_actions": [],
        "restricted_actions": [],
        "execution_results": {},
        "status": "pending",
        "error": None
    }

    config = {
        "configurable": {
            "thread_id": "approval-rejection-test"
        }
    }

    with patch(
        "app.agent.executor.generate_response",
        return_value="Thank you for the interview invitation. I confirm my availability."
    ), patch(
        "app.agent.executor.create_gmail_draft",
        return_value={
            "draft_id": "mock-draft-123",
            "message_id": "mock-message-123",
            "status": "created"
        }
    ):

        # First invocation: graph pauses for approval
        result = agent.invoke(initial_state, config=config)

        print("\n========== APPROVAL REQUEST ==========\n")
        print("Current execution:", result["execution_results"])

        # Resume with approval
        result = agent.invoke(
            Command(resume={"approved": True}),
            config=config
        )

        print("\n========== AFTER APPROVAL ==========\n")
        print("Execution results:", result["execution_results"])

        assert result["execution_results"]["calendar"]["status"] == "approved"

        print("\nApproval test passed!")


if __name__ == "__main__":
    main()
