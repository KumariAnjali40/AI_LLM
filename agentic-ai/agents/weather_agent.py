import json

from config.client import client
from tools.weather import get_weather


TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get current weather for a city",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string"
                    }
                },
                "required": ["city"]
            }
        }
    }
]


def run_agent(user_query):

    messages = [
        {
            "role": "user",
            "content": user_query
        }
    ]

    response = client.chat.completions.create(
        # model="gpt-5-mini",
        # for free use
        model="qwen3",
        messages=messages,
        tools=TOOLS
    )

    assistant_message = response.choices[0].message

    if not assistant_message.tool_calls:
        return assistant_message.content

    tool_call = assistant_message.tool_calls[0]

    args = json.loads(
        tool_call.function.arguments
    )

    weather_result = get_weather(
        args["city"]
    )

    messages.append(assistant_message)

    messages.append(
        {
            "role": "tool",
            "tool_call_id": tool_call.id,
            "content": weather_result
        }
    )

    final_response = client.chat.completions.create(
        # model="gpt-5-mini",
        # for locally use
        model="qwen3",
        messages=messages
    )

    return final_response.choices[0].message.content