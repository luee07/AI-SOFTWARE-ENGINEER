from langchain_core.messages import ToolMessage

from core.state import AgentState


def repository_analyzer_node(state: AgentState):

    print("\n===== Repository Analyzer =====")

    tool_outputs = []

    for message in state["messages"]:

        if isinstance(message, ToolMessage):
            tool_outputs.append(message.content)

    repository_context = "\n\n".join(tool_outputs)

    return {
        "repository_context": repository_context
    }