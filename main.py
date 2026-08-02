from langchain_core.messages import HumanMessage

from graph import graph
from core.state import AgentState

question = input("Ask: ")

state: AgentState = {
    "messages": [
        HumanMessage(content=question)
    ]
}

result = graph.invoke(state)

print("\n========== FINAL ==========\n")

for message in result["messages"]:
    print(type(message).__name__)
    print(message)
    print("-" * 80)