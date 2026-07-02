
# user input 
# prompt --> prompt template in langchain allow reusable prompts 
from dotenv import load_dotenv

from langgraph.graph import StateGraph, END
# END --> represents the stopping point of the workflow.
# StateGraph is the class used to create this workflow.
from typing import TypedDict, Annotated
# TypedDict, Annotated --> These define the state structure.
# Annotated --> These define the state structure.
import operator
# operator --> Used together with Annotated.
from langchain_core.messages import AnyMessage, SystemMessage, HumanMessage, ToolMessage
# These represent different participants in the conversation.
# ToolMessage --> Response from a tool.
# SystemMessage --> Instructions for the model.
# AnyMessage

# Can hold any message type: HumanMessage , AIMessage, ToolMessage , SystemMessage -->Useful when storing conversation history.
from langchain_openai import ChatOpenAI
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_ollama import ChatOllama

# TavilySearchResults --> TavilySearchResults

# search = TavilySearchResults(max_results=3)
# Then:
# search.invoke("Latest AI news")
# returns search results from the internet.

_ = load_dotenv()


# How they work together
# Imagine you build an agent.
# User asks question
#        ↓
# HumanMessage
#        ↓
# ChatOpenAI
#        ↓
# Agent decides:
# "I need web search"
#        ↓
# TavilySearchResults
#        ↓
# ToolMessage
#        ↓
# ChatOpenAI
#        ↓
# Final Answer
#        ↓
# END


# messages: Annotated[list, operator.add]
# old = ["Hello"]
# new = ["How are you?"]
# operator.add(old, new)
# Keep conversation history growing.

# So in one sentence:

# StateGraph → builds the workflow
# END → workflow stop point
# TypedDict → defines state structure
# Annotated + operator.add → tells LangGraph how to update state
# HumanMessage/SystemMessage/ToolMessage → conversation objects
# ChatOpenAI → the LLM
# TavilySearchResults → web search tool

tool = TavilySearchResults(max_results=4) #increased number of results
print(type(tool))
print(tool.name)

# now create agent state 
class AgentState(TypedDict):
    messages: Annotated[list[AnyMessage], operator.add]
    
    
# need three function 1) call Openai, 2) check action 3) implement action

class Agent:
    
    def __init__(self, model, tools, system = ""):
        self.system = system
        # Creates an empty LangGraph workflow.(Empty Flowchart --> Nothing is connected yet.)
        graph = StateGraph(AgentState)
        graph.add_node("llm", self.call_openai)
        
        # This node executes tools.
        graph.add_node("action", self.take_action)
        
        # Conditional Routing
        graph.add_conditional_edges(
            "llm",
            self.exists_action,
            {True: "action", False: END}
        )
        # After tool execution:Always go back to the model.Why? Because tools only return data.
        graph.add_edge("action", "llm")
        
        # Tells LangGraph: Start execution here. (Without this line: LangGraph wouldn't know ,which node runs first.)
        
        graph.set_entry_point("llm")
        
        # Stores: the compiled runnable graph
        self.graph = graph.compile() 
        
        #  Creates:

       # {
       #     "search": search_tool,
       #     "calculator": calculator_tool
       # }
       # Dictionary lookup.
    
        self.tools = {t.name: t for t in tools}
        
        # This is where the model learns what tools exist. Without it: LLM knows nothing about your tools.
        self.model = model.bind_tools(tools)
        
        
    
    def call_openai(self, state: AgentState):
        messages = state['messages']
        if self.system:
            messages = [SystemMessage(content=self.system)] + messages
        message = self.model.invoke(messages)
        return {'messages': [message]}
    
    
    def take_action(self, state: AgentState):
        # last message --> Get the tool requests from the latest AI message.
        tool_calls = state['messages'][-1].tool_calls
        
        # Prepare a list for tool outputs.
        results = []
        # tool_calls is an array -- Loop through every tool request.
        
    #     tool_calls=[
    #     {
    #         "id":"call_123",
    #         "name":"tavily_search",
    #         "args":{
    #             "query":"weather in delhi"
    #         }
    #     }
    #   ]
        for t in tool_calls:
            print(f"Calling: {t}")
            if not t['name'] in self.tools:      # check for bad tool name from LLM
                print("\n ....bad tool name....")
                result = "bad tool name, retry"  # instruct LLM to retry if bad
            else:
                result = self.tools[t['name']].invoke(t['args'])
                
            # This converts raw tool output into a message the LLM understands
            results.append(ToolMessage(tool_call_id=t['id'], name=t['name'], content=str(result)))
        print("Back to the model!")
        return {'messages': results}
    
    
    # Did the LLM ask for a tool?
    
    def exists_action(self, state: AgentState):
        # last item in the list
        result = state['messages'][-1]
        return len(result.tool_calls) > 0
    
    
    
prompt = """You are a smart research assistant. Use the search engine to look up information. \
You are allowed to make multiple calls (either together or in sequence). \
Only look up information when you are sure of what you want. \
If you need to look up some information before asking a follow up question, you are allowed to do that!
"""


# model = ChatOpenAI(model="gpt-3.5-turbo")  #reduce inference cost (not using as i am using local)

model = ChatOllama(
    # model="gemma3:4b",
    model="qwen3:8b",
    temperature=0
)

abot = Agent(model, [tool], system=prompt)

# for printing the langraph --> visula representation

print(
    abot.graph.get_graph().draw_mermaid()
)


messages = [HumanMessage(content="What is the weather in sf?")]
result = abot.graph.invoke({"messages": messages})



messages = [HumanMessage(content="What is the weather in SF and LA?")]
result = abot.graph.invoke({"messages": messages})

print(result['messages'][-1].content, "this is the answer which i am getting")

