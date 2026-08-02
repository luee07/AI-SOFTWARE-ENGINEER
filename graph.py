from langgraph.graph import StateGraph , START , END
from langgraph.prebuilt import ToolNode

from core.state import AgentState
from agents.planner import planner_node
from core.tools import TOOLS
from core.router import should_continue

builder = StateGraph(AgentState)

builder.add_node("planner", planner_node)

builder.add_node("tools", ToolNode(TOOLS))

builder.add_edge(START, "planner")

builder.add_conditional_edges("planner", should_continue, {
    "tools": "tools",
    "end": END
})

builder.add_edge("tools", "planner")

graph = builder.compile()
