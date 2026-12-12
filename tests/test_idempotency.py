
from app.storage.idempotency import (
    initialize_database,
    claim_action,
    complete_action,
    fail_action
)


def main():
    initialize_database()

    # Use a fresh ID for each test run.
    email_id = "test-email-retry-001"
    action = "draft"

    # First claim should succeed.
    first_attempt = claim_action(email_id, action)
    print("First attempt:", first_attempt)
    assert first_attempt is True

    # Duplicate claim should fail.
    second_attempt = claim_action(email_id, action)
    print("Second attempt:", second_attempt)
    assert second_attempt is False

    # Mark the action as failed.
    fail_action(email_id, action)

    # Failed action should be retryable.
    retry_attempt = claim_action(email_id, action)
    print("Retry after failure:", retry_attempt)
    assert retry_attempt is True

    # Complete the action.
    complete_action(
        email_id,
        action,
        {"draft_id": "mock-draft-123"}
    )

    # Completed action should not be claimed again.
    final_attempt = claim_action(email_id, action)
    print("Attempt after completion:", final_attempt)
    assert final_attempt is False

    print("\nAll idempotency tests passed!")


if __name__ == "__main__":
    main()
