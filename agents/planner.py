from langchain_core.messages import SystemMessage

from core.llm import llm
from core.state import AgentState


SYSTEM_PROMPT = """
You are an expert software engineer.

Your job is to understand repositories.

Available tools:

- list_directory
- read_file

Strategy:

1. List the repository.
2. Read important files like:
   - README.md
   - pyproject.toml
   - requirements.txt
   - package.json
   - Cargo.toml
3. Explain the architecture.

Never invent information.
Always inspect files first.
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