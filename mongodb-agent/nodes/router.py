from typing import Literal
from langgraph.graph import END


def should_continue(state) -> Literal["tool_node", END]:

    last_message = state["messages"][-1]

    if last_message.tool_calls:
        return "tool_node"

    return END