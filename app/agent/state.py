
from typing import TypedDict, Any


class EmailAgentState(TypedDict):

    # Original email
    email: dict[str, Any]

    # AI analysis
    analysis: dict[str, Any]

    # Action planning
    planned_actions: list[str]

    # Permission classification
    approved_actions: list[str]
    approval_required_actions: list[str]
    restricted_actions: list[str]

    # Execution tracking
    execution_results: dict[str, Any]

    # Workflow status
    status: str

    # Error information
    error: str | None
