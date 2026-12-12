from app.agent.graph import build_email_agent
from langgraph.types import Command

from app.agent.graph import build_email_agent
from langgraph.types import Command


def main():

    agent = build_email_agent()

    initial_state = {
        "email": {
            "subject": "Technical Interview Invitation",
            "body": """
            Your Python Developer interview is scheduled
            for 12 December 2026 at 10:00 AM.
            Please confirm your availability.
            """
        },
        "analysis": {},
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

    # First invocation: pause at approval
    result = agent.invoke(initial_state, config=config)

    print("\n========== APPROVAL REQUEST ==========\n")
    print("Execution before approval:", result["execution_results"])

    assert result["execution_results"]["calendar"] == "awaiting_approval"

    # Resume with rejection
    result = agent.invoke(
        Command(resume={"approved": False}),
        config=config
    )

    print("\n========== AFTER REJECTION ==========\n")
    print("Execution results:", result["execution_results"])

    assert result["execution_results"]["calendar"] == "rejected"

    print("\nComplete graph rejection test passed!")


if __name__ == "__main__":
    main()
