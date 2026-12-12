from app.agent.permissions import check_permissions


def main():

    state = {
        "planned_actions": [
            "draft",
            "calendar",
            "organize",
            "reminder"
        ]
    }

    result = check_permissions(state)

    print("\n========== PERMISSION CHECK ==========\n")

    print("Automatic:", result["approved_actions"])
    print("Approval Required:", result["approval_required_actions"])
    print("Restricted:", result["restricted_actions"])

    assert set(result["approved_actions"]) == {
        "draft", "organize", "reminder"
    }

    assert result["approval_required_actions"] == ["calendar"]

    assert result["restricted_actions"] == []

    print("\nAll permission tests passed!")


if __name__ == "__main__":
    main()