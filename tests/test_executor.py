from app.agent.executor import execute_actions


def main():

    state = {
        "planned_actions": [
            "draft",
            "calendar",
            "organize"
        ]
    }

    result = execute_actions(state)

    print("\n========== EXECUTION ENGINE ==========\n")

    for action, status in result["execution_results"].items():
        print(f"{action}: {status}")

    print("\nWorkflow Status:", result["status"])

    assert result["execution_results"] == {
        "draft": "pending",
        "organize": "pending",
        "calendar": "awaiting_approval"
    }

    assert result["status"] == "execution_planned"

    print("\nAll executor tests passed!")


if __name__ == "__main__":
    main()