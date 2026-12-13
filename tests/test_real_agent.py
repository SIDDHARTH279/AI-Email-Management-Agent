
from langgraph.types import Command

from app.gmail.service import get_latest_emails
from app.agent.graph import build_email_agent


def main():

    # 1. Fetch real emails
    emails = get_latest_emails(max_results=50)

    # 2. Dynamically select a Siemens application email
    target_email = next(
        (
            email for email in emails
            if "siemens.com" in email.get("sender", "").lower()
            and "application" in email.get("subject", "").lower()
        ),
        None
    )

    if target_email is None:
        raise ValueError("No Siemens application email found in the latest 50 emails.")

    email = target_email

    print("\n========== SELECTED EMAIL ==========\n")
    print("Subject:", email["subject"])
    print("Sender:", email["sender"])
    print("Email ID:", email["id"])

    # 3. Build agent
    agent = build_email_agent()

    initial_state = {
        "email": email,
        "analysis": {},
        "execution_results": {},
        "status": "pending",
        "error": None,
        "planned_actions": [],
        "approved_actions": [],
        "approval_required_actions": [],
        "restricted_actions": []
    }

    config = {
        "configurable": {
            "thread_id": f"real-email-{email['id']}"
        }
    }

    # 4. Execute the workflow
    print("\n========== FIRST EXECUTION ==========\n")

    result = agent.invoke(initial_state, config=config)

    print("Analysis:", result.get("analysis"))
    print("Planned actions:", result.get("planned_actions"))
    print("Execution results:", result.get("execution_results"))

    # 5. Test duplicate execution prevention
    print("\n========== DUPLICATE EXECUTION TEST ==========\n")

    second_result = agent.invoke(initial_state, config=config)

    print("Second execution:", second_result.get("execution_results"))

    for action in result.get("planned_actions", []):

        action_result = second_result.get(
            "execution_results", {}
        ).get(action)

        assert action_result is not None, (
            f"Missing result for action: {action}"
        )

        assert action_result.get("status") == "skipped", (
            f"Duplicate action was not skipped: {action}"
        )

    print("\nReal duplicate prevention test passed!")

    # 6. Handle calendar approval without approving it
    if result.get("approval_required_actions"):

        result = agent.invoke(
            Command(resume={"approved": False}),
            config=config
        )

        print("\nCalendar action rejected for this test.")

    # 7. Final results
    print("\n========== FINAL RESULTS ==========\n")

    print("Analysis:", result.get("analysis"))
    print("Planned actions:", result.get("planned_actions"))
    print("Execution results:", result.get("execution_results"))

    draft_result = result.get(
        "execution_results", {}
    ).get("draft")

    if draft_result and draft_result.get("status") == "success":
        print("\nReal Gmail draft created successfully!")

    elif draft_result and draft_result.get("status") == "skipped":
        print("\nDraft skipped: already processed.")

    else:
        print("\nNo draft was created.")

    print("\nIntegration test completed!")


if __name__ == "__main__":
    main()
