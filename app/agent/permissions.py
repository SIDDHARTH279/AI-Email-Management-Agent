
from app.agent.state import EmailAgentState


AUTOMATIC_ACTIONS = {
    "organize",
    "draft",
    "reminder"
}

APPROVAL_REQUIRED_ACTIONS = {
    "calendar"
}

RESTRICTED_ACTIONS = {
    "send_email",
    "delete_email",
    "make_payment"
}


def check_permissions(state: EmailAgentState) -> dict:
    """Check permissions for every planned action."""

    actions = state["planned_actions"]

    approved_actions = []
    approval_required = []
    restricted_actions = []

    for action in actions:

        if action in AUTOMATIC_ACTIONS:
            approved_actions.append(action)

        elif action in APPROVAL_REQUIRED_ACTIONS:
            approval_required.append(action)

        else:
            # Block restricted and unknown actions
            restricted_actions.append(action)

    return {
        "approved_actions": approved_actions,
        "approval_required_actions": approval_required,
        "restricted_actions": restricted_actions,
        "status": "permissions_checked"
    }
