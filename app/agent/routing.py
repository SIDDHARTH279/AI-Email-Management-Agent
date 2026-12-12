from app.agent.state import EmailAgentState

def route_email(state: EmailAgentState) -> str:

    '''Determine the next workflow based on email analysis'''

    analysis = state['analysis']
    
    if analysis.get("event_datetime"):
        return "calendar"

    if analysis.get("deadline"):
        return "reminder"

    if analysis.get("requires_response"):
        return "draft"

    return "organize"