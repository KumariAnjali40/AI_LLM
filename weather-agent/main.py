
from openai import OpenAI
from dotenv import load_dotenv
import requests

load_dotenv()


# client = OpenAI()

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)


def main():
    user_query = input("> ")
    response = client.chat.completions.create(
        # model = "gpt-4o",
        model="qwen3",
        messages= [
            {"role": "user", "content" : user_query}
        ]
    )
    
    print(f"res:{response.choices[0].message.content}")
    
    
