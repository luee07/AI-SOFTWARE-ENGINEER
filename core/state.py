from typing import Annotated
from typing_extensions import TypedDict, NotRequired

from langgraph.graph.message import add_messages
from langchain_core.messages import anymessage

class AgentState(TypedDict):

    messages: Annotated[list, add_messages]

    repository_context: NotRequired[str]

    final_answer: NotRequired[str]