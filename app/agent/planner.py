from app.agent.state import EmailAgentState


def plan_actions(state: EmailAgentState) -> dict:
    """Generate an action plan based on email analysis."""

    analysis = state["analysis"]
    actions = []

    if analysis.get("requires_response"):
        actions.append("draft")

    if analysis.get("event_datetime"):
        actions.append("calendar")

    if analysis.get("deadline"):
        actions.append("reminder")

    # Every email should be organized
    actions.append("organize")

    return {
        "planned_actions": actions,
        "status": "action_plan_created"
    }