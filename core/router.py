from core.state import AgentState


def should_continue(state: AgentState) -> str:
    """ 
       Deciede whether to execute a tool or finish the execution based on the current state of the agent.
    """

    last_message = state["messages"][-1]
    if getattr(last_message, "tool_name", None):
        return "tools"
    return "end"