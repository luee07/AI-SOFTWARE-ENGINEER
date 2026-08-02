from langchain_core.messages import HumanMessage , SystemMessage

from core.state import AgentState
from core.llm import llm

WRITER_PROMPT = """
You are an expert software architect.

Explain the repository clearly.

Do not invent information.

Only use the repository context.
"""

def writer_node(state: AgentState):

    print("\n===== Writer =====")

    prompt = f"""
Repository Context

{state.get("repository_context", "")}
"""

    response = llm.invoke(
        [
            SystemMessage(content=WRITER_PROMPT),
            HumanMessage(content=prompt),
        ]
    )

    return {
        "final_answer": response.content
    }