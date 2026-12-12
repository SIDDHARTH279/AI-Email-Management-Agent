from app.agent.nodes import analyze_email_node


def main():
    state = {
        "email": {
            "subject": "Interview Invitation",
            "body": """
            Your Python Developer interview is scheduled
            for 12 December 2026 at 10:00 AM.
            Please confirm your availability.
            """
        },
        "analysis": {},
        "selected_action": "",
        "requires_approval": False,
        "status": "pending",
        "error": None
    }

    result = analyze_email_node(state)

    print("\n========== AGENT NODE OUTPUT ==========\n")

    print("Status:", result["status"])
    print("Category:", result["analysis"]["category"])
    print("Action Required:", result["analysis"]["action_required"])
    print("Event:", result["analysis"]["event_datetime"])

    assert result["status"] == "analyzed"
    assert result["analysis"]["category"] == "Work"
    assert result["analysis"]["action_required"] is True

    print("\nAgent node test passed!")


if __name__ == "__main__":
    main()