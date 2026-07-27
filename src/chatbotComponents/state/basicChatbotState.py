from typing_extensions import TypedDict
from typing import Annotated
from langgraph.graph.message import add_messages

class State(TypedDict):
    """
    this is the structure of state of the basicChatbot's graph
    """
    messages:Annotated[list,add_messages]


