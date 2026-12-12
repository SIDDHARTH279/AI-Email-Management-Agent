from unittest.mock import patch
from uuid import uuid4

from app.agent.executor import execute_actions


def create_test_state(actions):
    return {
        "email": {
            "id": f"test-email-{uuid4()}",
            "sender": "interviewer@example.com",
            "subject": "Python Developer Interview",
            "body": "Please confirm your interview availability.",
            "thread_id": "test-thread"
        },
        "analysis": {},
        "planned_actions": actions
    }


def test_successful_draft_creation():

    state = create_test_state(["draft", "calendar", "organize"])

    with patch(
        "app.agent.executor.generate_response",
        return_value="Thank you for the invitation. I confirm my availability."
    ) as mock_llm:

        with patch(
            "app.agent.executor.create_gmail_draft",
            return_value={
                "draft_id": "test-draft-123",
                "message_id": "test-message-123",
                "status": "created"
            }
        ) as mock_gmail:

            result = execute_actions(state)

    print("\n========== SUCCESSFUL DRAFT TEST ==========")
    print("Execution results:", result["execution_results"])

    assert result["execution_results"]["draft"]["status"] == "success"
    assert result["execution_results"]["draft"]["draft_id"] == "test-draft-123"
    assert result["execution_results"]["calendar"]["status"] == "awaiting_approval"

    mock_llm.assert_called_once()
    mock_gmail.assert_called_once()

    print("Successful draft creation test passed!")


def test_draft_creation_failure():

    state = create_test_state(["draft"])

    with patch(
        "app.agent.executor.generate_response",
        return_value="Thank you for the invitation."
    ):

        with patch(
            "app.agent.executor.create_gmail_draft",
            side_effect=Exception("Gmail API unavailable")
        ):

            result = execute_actions(state)

    assert result["execution_results"]["draft"]["status"] == "failed"

    print("Draft failure handling test passed!")


def test_duplicate_draft_prevention():

    state = create_test_state(["draft"])

    with patch(
        "app.agent.executor.generate_response",
        return_value="Thank you for your email."
    ) as mock_llm:

        with patch(
            "app.agent.executor.create_gmail_draft",
            return_value={
                "draft_id": "test-draft-456",
                "message_id": "test-message-456",
                "status": "created"
            }
        ) as mock_gmail:

            # First execution
            first_result = execute_actions(state)

            # Second execution with the same email
            second_result = execute_actions(state)

    assert first_result["execution_results"]["draft"]["status"] == "success"

    assert second_result["execution_results"]["draft"]["status"] == "skipped"

    # Groq and Gmail should only be called during the first execution.
    mock_llm.assert_called_once()
    mock_gmail.assert_called_once()

    print("Duplicate draft prevention test passed!")


if __name__ == "__main__":
    test_successful_draft_creation()
    test_draft_creation_failure()
    test_duplicate_draft_prevention()

    print("\nAll executor tests passed!")