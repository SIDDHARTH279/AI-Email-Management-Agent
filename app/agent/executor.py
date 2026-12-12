from app.agent.state import EmailAgentState
from app.agent.permissions import check_permissions


def execute_actions(state: EmailAgentState) -> dict:
    """Execute actions that are permitted automatically."""

    permission_result = check_permissions(state)

    approved_actions = permission_result["approved_actions"]
    approval_required = permission_result["approval_required_actions"]
    restricted = permission_result["restricted_actions"]

    execution_results = {}

    for action in approved_actions:
        execution_results[action] = "pending"

    for action in approval_required:
        execution_results[action] = "awaiting_approval"

    for action in restricted:
        execution_results[action] = "blocked"

    return {
        "execution_results": execution_results,
        "status": "execution_planned"
    }