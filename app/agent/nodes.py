from app.ai.analyzer import analyze_email
from app.agent.state import EmailAgentState
from app.agent.planner import plan_actions
from app.agent.permissions import check_permissions
from app.agent.executor import execute_actions


def analyze_email_node(state: EmailAgentState) -> dict:
    """Analyze the incoming email using the existing AI analyzer."""

    email = state["email"]

    analysis = analyze_email(
        subject=email["subject"],
        body=email["body"]
    )

    return {
        "analysis": analysis.model_dump(),
        "status": "analyzed",
        "error": None
    }


def organize_node(state: EmailAgentState) -> dict:
    return {"selected_action": "organize", "status": "organization_pending"}


def draft_node(state: EmailAgentState) -> dict:
    return {"selected_action": "draft", "status": "draft_pending"}


def calendar_node(state: EmailAgentState) -> dict:
    return {"selected_action": "calendar", "status": "calendar_pending"}


def reminder_node(state: EmailAgentState) -> dict:
    return {"selected_action": "reminder", "status": "reminder_pending"}

def action_planner_node(state: EmailAgentState) -> dict:
    return plan_actions(state)


def permission_node(state: EmailAgentState) -> dict:
    return check_permissions(state)

def execution_node(state: EmailAgentState) -> dict:
    return execute_actions(state)

# def approval_node(state: EmailAgentState) -> dict:
#     return approval_node(state)