from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()


client = OpenAI(
    api_key = "", 
    base_url = ""
)

response = client.chat.completions.create(
    model = "",
    messages= [
        # system prompt
        {"role": "system", "content": "you are an expert of maths and ans only and only maths related question"},
        {"role": "user", "content": "Hii, i am anjali"}
    ]
)

print(response.choices[0].message.content)


