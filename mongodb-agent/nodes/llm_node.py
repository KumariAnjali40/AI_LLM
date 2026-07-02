from langchain_ollama import ChatOllama
from langchain.messages import SystemMessage

from config import MODEL_NAME
from tools.mongo_tools import mongo_query
from tools.schema_tools import get_available_collections


tools = [
    mongo_query,
    get_available_collections
]

model = ChatOllama(
    model=MODEL_NAME,
    temperature=0
)

model_with_tools = model.bind_tools(tools)


def llm_node(state):

    response = model_with_tools.invoke(
        [
            SystemMessage(
                content="""
                You are a MongoDB assistant.

                First inspect collections.

                Then query the correct collection.

                Answer user questions.
                """
            )
        ]
        + state["messages"]
    )

    return {
        "messages": [response],
        "llm_calls": state.get("llm_calls", 0) + 1
    }