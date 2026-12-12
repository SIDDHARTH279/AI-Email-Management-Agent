from app.agent.routing import route_email


def main():
    test_cases = [
        {
            "name": "Interview Email",
            "analysis": {
                "event_datetime": "2026-12-12T10:00:00",
                "deadline": None,
                "requires_response": True
            },
            "expected": "calendar"
        },
        {
            "name": "Payment Reminder",
            "analysis": {
                "event_datetime": None,
                "deadline": "2026-12-15",
                "requires_response": False
            },
            "expected": "reminder"
        },
        {
            "name": "Reply Required",
            "analysis": {
                "event_datetime": None,
                "deadline": None,
                "requires_response": True
            },
            "expected": "draft"
        },
        {
            "name": "Newsletter",
            "analysis": {
                "event_datetime": None,
                "deadline": None,
                "requires_response": False
            },
            "expected": "organize"
        }
    ]

    for test in test_cases:
        state = {"analysis": test["analysis"]}
        result = route_email(state)

        print(f"{test['name']}: {result}")

        assert result == test["expected"]

    print("\nAll routing tests passed!")


if __name__ == "__main__":
    main()