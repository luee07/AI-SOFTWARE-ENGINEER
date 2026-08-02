from langchain_core.messages import SystemMessage

from core.llm import llm
from core.state import AgentState


SYSTEM_PROMPT = """
You are an expert software engineer.

Your job is to understand software projects.

If you need information about the repository,
use the available tools.

Never guess.
"""


def planner_node(state: AgentState):

    print("\n===== Planner =====")

    response = llm.invoke(
        [
            SystemMessage(content=SYSTEM_PROMPT),
            *state["messages"],
        ]
    )

    return {
        "messages": [response]
    }