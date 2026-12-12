from langgraph.types import interrupt


def approval_node(state):

    execution_results = state["execution_results"].copy()

    pending_approvals = [
        action
        for action in state["approval_required_actions"]
        if execution_results.get(action) == "awaiting_approval"
    ]

    for action in pending_approvals:

        approval_request = {
            "action": action,
            "message": f"Do you approve this action?"
        }

        decision = interrupt(approval_request)

        if decision.get("approved") is True:
            execution_results[action] = "approved"
        else:
            execution_results[action] = "rejected"

    return {
        "execution_results": execution_results,
        "status": "approval_completed"
    }