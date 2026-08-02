from langgraph.graph import StateGraph , START , END
from langgraph.prebuilt import ToolNode

from core.state import AgentState
from agents.planner import planner_node
from core.tools import TOOLS
from core.router import should_continue
from agents.repository_analyzer import repository_analyzer_node
from agents.writer import writer_node

builder = StateGraph(AgentState)

builder.add_node("planner", planner_node)
builder.add_node("tools", ToolNode(TOOLS))
builder.add_node("repository_analyzer", repository_analyzer_node)
builder.add_node("writer", writer_node)

builder.add_edge(START, "planner")

builder.add_conditional_edges("planner", should_continue, {
    "tools": "tools",
    "end": "repository_analyzer"
})

builder.add_edge("tools", "planner")
builder.add_edge("repository_analyzer", "writer")
builder.add_edge("writer", END)

graph = builder.compile()
