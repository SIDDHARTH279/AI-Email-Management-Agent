from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver

from app.agent.state import EmailAgentState

from app.agent.nodes import (
    analyze_email_node,
    action_planner_node,
    permission_node,
    execution_node
)

from app.agent.approval import approval_node


def route_after_execution(state: EmailAgentState) -> str:

    execution_results = state["execution_results"]

    pending_approvals = [
        action
        for action in state["approval_required_actions"]
        if execution_results.get(action, {}).get("status")
        == "awaiting_approval"
    ]

    if pending_approvals:
        return "approval"

    return "end"


def build_email_agent():

    graph = StateGraph(EmailAgentState)

    # Register nodes
    graph.add_node("analyze", analyze_email_node)
    graph.add_node("plan_actions", action_planner_node)
    graph.add_node("check_permissions", permission_node)
    graph.add_node("execute", execution_node)
    graph.add_node("approval", approval_node)

    # Connect nodes
    graph.add_edge(START, "analyze")
    graph.add_edge("analyze", "plan_actions")
    graph.add_edge("plan_actions", "check_permissions")
    graph.add_edge("check_permissions", "execute")

    # Conditional approval routing
    graph.add_conditional_edges(
        "execute",
        route_after_execution,
        {
            "approval": "approval",
            "end": END
        }
    )

    graph.add_edge("approval", END)

    # Checkpointer
    checkpointer = InMemorySaver()

    return graph.compile(checkpointer=checkpointer)