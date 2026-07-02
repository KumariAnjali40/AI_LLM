from langchain.messages import ToolMessage

from tools.mongo_tools import mongo_query
from tools.schema_tools import get_available_collections


tools_by_name = {
    "mongo_query": mongo_query,
    "get_available_collections": get_available_collections
}


def tool_node(state):

    results = []

    for tool_call in state["messages"][-1].tool_calls:

        tool = tools_by_name[tool_call["name"]]

        observation = tool.invoke(
            tool_call["args"]
        )

        results.append(
            ToolMessage(
                content=str(observation),
                tool_call_id=tool_call["id"]
            )
        )

    return {
        "messages": results
    }