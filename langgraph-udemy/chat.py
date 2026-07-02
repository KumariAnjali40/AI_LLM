from typing_extensions import TypedDict
from typing import Annotated
from langgraph.graph.message import add_messages
from langgraph.graph import StateGraph, START, END
from langchain.chat_models import init_chat_model
from langchain_ollama import ChatOllama


# llm = init_chat_model(
#     model= "llama3.2",
#     model_provider=""
# )

llm = ChatOllama(
    model="llama3.2"
)


class State(TypedDict):
    messages: Annotated[list, add_messages]
    
    
def chatbot(state:State):
    # print("\n\nWe are inside the Chatbot node", state)
    response = llm.invoke(state.get("messages"))
    return {"messages": [response]}
    
    
def samplenode(state:State):
    print("\n\nWe are inside the sample node", state)
    return {"messages": ["Sample messages appended"]}
    
    
    
graph_builder = StateGraph(State)

graph_builder.add_node("chatbot", chatbot)
graph_builder.add_node("samplenode", samplenode)

graph_builder.add_edge(START, "chatbot")
graph_builder.add_edge("chatbot", "samplenode")
graph_builder.add_edge("samplenode", END)


graph = graph_builder.compile()


#run

updated_state = graph.invoke(State({"messages": ["Hii, my name is Anjali"]}))

print("\n\nupdated_state", updated_state)