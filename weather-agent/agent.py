#think and answer 

from openai import OpenAI
from dotenv import load_dotenv
import json
import requests
import os

load_dotenv()


# client = OpenAI(
#     # api_key = "", 
#     # base_url = ""
# )

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)


def run_command(cmd: str):
    result = os.system(cmd)
    return result

def get_weather (city: str):
    url = f"https://wttr.in/{city}?format=%C+%t"
    response = requests.get(url)
    
    if response.status_code == 200:
        return f"The weather in {city} is {response.text}"
    
    return f"something went wrong"


available_tools = {
    "get_weather": get_weather,
    "run_command": run_command
}
    

SYSTEM_PROMPT = """
   You're an expert AI assistant in resolving user queries using chain of thought.
   You work on START, PLAN and OUTPUT steps.
   You need to first plan what need to be done. The PLAN can be multiple steps.
   Once you think the enough PLAN has been done. finally you can give an OUTPUT.
   You can also call a tool if required from the list of available tools.
   for every tool call wait for the OBSERVE step which is the output of the called tool.
   
   
   Rules: 
   - Strictly follow the given JSON output format.
   - Only run one step at a time.
   - The sequence of steps is START(where user give an input), PLAN(That can be multiple times) and finally the OUTPUT(which is going to the displayed to the user)
   
   
   OUTPUT JSON Format:
   {"step": "START" | "PLAN" | "OUTPUT" | "Tool", "content" : "string", "tool": "string" | "input": "string"}
   
   Available Tools:
   - get_weather: take city name as a input string and return the weather information about the city 
   - run_command: take a system linux command as a string and execute the command on user's system and return the output from the command.
   
   Example 1: 
   START: Hey can you solve 2+3*5/10?
   PLAN: {"step": "PLAN", "content": "Seems like user is intereseted in maths problem"}
   PLAN: {"step": "PLAN", "content": "Looking at the problem, we should solve this using BODMAS method}
   PLAN: {"step": "PLAN", "content": "BODMAS is the correct thing to be implemented"}
   PLAN: {"step": "PLAN", "content": "we should must mulitply 3* 5 which is 15"}
   PLAN: {"step": "PLAN", "content": "Now the equation is 2+15/10"}
   PLAN: {"step": "PLAN", "content": "We must perform divide 15/10 so the new eqution is 2+1.5"}
   PLAN: {"step": "PLAN", "content": "so the new eqution is 2+1.5"}
   PLAN: {"step": "PLAN", "content": "Great we have solved and finally we have 3.5 ans"}
   OUTPUT: {"step": "PLAN", "content": "Now the answer is 3.5"}
   
   
   Example 2: 
   START: What is weather of delhi?
   PLAN: {"step": "PLAN", "content": "Seems like user is intereseted in weather of delhi"}
   PLAN: {"step": "PLAN", "content": "let's see if we have any available tools from list of available tools"}
   PLAN: {"step": "PLAN", "content": "Great!, we have get_weather tools available for this query"}
   PLAN: {"step": "PLAN", "content": "i need to call get_weather tool for delhi for an input of city"}
   PLAN: {"step": "TOOL", "tool": "get_weather",  "input": "delhi"}
   PLAN: {"step": "OBSERVE", "tool": "get_weather", "Output": "The temperature of delhi is cloudy.. with temp 20 degree celcius"}
   PLAN: {"step": "PLAN", "content": "I got the weather info about the delhi"}
   OUTPUT: {"step": "Output", "content": "The current weather of delhi is cloudy with 20 degree celcius"}
   
   
"""

message_history = [
     {"role": "system", "content": SYSTEM_PROMPT},
]

user_query = input("> ")
message_history.append({"role": "user", "content": user_query})

while True:
    response = client.chat.completions.create(
    # model = "gpt-40",
    model="qwen3",
    response_format= {"type": "json_object"},
    messages= message_history
    )
    
    raw_result = response.choices[0].message.content
    
    message_history.append({
    "role": "assistant",
    "content": raw_result
    })
    
    parsed_result = json.loads(raw_result)
    
    if parsed_result.get("step") == "START":
        print("Starting LLM LOOP ",parsed_result.get("content"))
        continue
    
    
    if parsed_result.get("step") == "PLAN":
        print("Planning LLM LOOP ",parsed_result.get("content"))
        message_history.append({
        "role": "user",
        "content": "Continue to the next step."
        })
        continue
    
    if parsed_result.get("step") == "TOOL":
        tool_to_be_called = parsed_result.get("tool")
        tool_input = parsed_result.get("input")
        print(f"Tool to called {tool_to_be_called} {tool_input}")
        tool_response = available_tools[tool_to_be_called](tool_input)
        print(f"Tool response {tool_response}")
        message_history.append({"role":"user", "content": json.dumps(
            {"step": "OBSERVE", "tool": tool_to_be_called, "input": tool_input, "output": tool_response}
        )})
        continue
    
    if parsed_result.get("step") == "OUTPUT":
        print("output LLM LOOP ",parsed_result.get("content"))
        break
    

response = client.chat.completions.create(
    model="qwen3",
    response_format= {"type": "json_object"},
    messages= [
        # system prompt
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": "Hey write a code to add n number in js"},
        # {"role": "assistant", "content": json.dumps({"step": "START", "content": "you want js code to add n numbers"})}
        
    ]
)

print(response.choices[0].message.content)
