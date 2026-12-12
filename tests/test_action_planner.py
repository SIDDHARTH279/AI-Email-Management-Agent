from app.agent.planner import plan_actions


def main():

    test_cases = [
        {
            "name": "Interview Email",
            "analysis": {
                "requires_response": True,
                "event_datetime": "2026-12-12T10:00:00",
                "deadline": None
            },
            "expected": ["draft", "calendar", "organize"]
        },
        {
            "name": "Payment Reminder",
            "analysis": {
                "requires_response": False,
                "event_datetime": None,
                "deadline": "2026-12-15"
            },
            "expected": ["reminder", "organize"]
        },
        {
            "name": "Newsletter",
            "analysis": {
                "requires_response": False,
                "event_datetime": None,
                "deadline": None
            },
            "expected": ["organize"]
        }
    ]

    for test in test_cases:

        state = {"analysis": test["analysis"]}

        result = plan_actions(state)

        print(f"\n{test['name']}:")
        print("Planned actions:", result["planned_actions"])

        assert result["planned_actions"] == test["expected"]

    print("\nAll action planner tests passed!")


if __name__ == "__main__":
    main()