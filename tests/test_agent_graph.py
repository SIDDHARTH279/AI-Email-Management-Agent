
from unittest.mock import patch

from langgraph.types import Command
from app.agent.graph import build_email_agent

from uuid import uuid4

def main():

    agent = build_email_agent()

    initial_state = {
        "email": {
            "id": f"test-email-{uuid4()}",
            "sender": "interviewer@example.com",
            "subject": "Technical Interview Invitation",
            "body": """
            Your Python Developer interview is scheduled
            for 12 December 2026 at 10:00 AM.
            Please confirm your availability.
            """,
            "thread_id": "test-thread"
        },
        "analysis": {
            "category": "Work",
            "requires_response": True,
            "event_datetime": "2026-12-15T11:00:00",
            "deadline": None
        },
        "execution_results": {},
        "status": "pending",
        "error": None,
        "planned_actions": [],
        "approved_actions": [],
        "approval_required_actions": [],
        "restricted_actions": [],
    }

    config = {
        "configurable": {
            "thread_id": "complete-graph-rejection-test"
        }
    }

    # Mock external API calls to prevent real Gmail drafts
    with patch(
        "app.agent.executor.generate_response",
        return_value="Thank you for the invitation. I confirm my availability."
    ), patch(
        "app.agent.executor.create_gmail_draft",
        return_value={
            "draft_id": "mock-draft-123",
            "message_id": "mock-message-123",
            "status": "created"
        }
    ), patch(
        "app.agent.executor.get_gmail_label_id",
        return_value="mock-label-123"
    ), patch(
        "app.agent.executor.apply_gmail_label",
        return_value={
            "email_id": initial_state["email"]["id"],
            "label_ids": ["mock-label-123"],
            "status": "applied"
        }
    ):

    # Keep your existing graph invocation and approval tests here.

        # First invocation: pause for approval
        result = agent.invoke(initial_state, config=config)

        print("\n========== APPROVAL REQUEST ==========\n")
        print("Execution before approval:", result["execution_results"])

        assert result["execution_results"]["draft"]["status"] == "success"
        assert result["execution_results"]["calendar"]["status"] == "awaiting_approval"

        # Resume with rejection
        result = agent.invoke(
            Command(resume={"approved": False}),
            config=config
        )

        print("\n========== AFTER REJECTION ==========\n")
        print("Execution results:", result["execution_results"])

        assert result["execution_results"]["calendar"]["status"] == "rejected"

        print("\nComplete graph rejection test passed!")


if __name__ == "__main__":
    main()
