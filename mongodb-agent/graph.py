from langgraph.graph import (
    StateGraph,
    START,
    END
)

from state import AgentState

from nodes.llm_node import llm_node
from nodes.tool_node import tool_node
from nodes.router import should_continue


builder = StateGraph(AgentState)

builder.add_node(
    "llm_node",
    llm_node
)

builder.add_node(
    "tool_node",
    tool_node
)

builder.add_edge(
    START,
    "llm_node"
)

builder.add_conditional_edges(
    "llm_node",
    should_continue,
    ["tool_node", END]
)

builder.add_edge(
    "tool_node",
    "llm_node"
)

graph = builder.compile()