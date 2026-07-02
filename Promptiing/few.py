# zero shot prompting
# Think of zero-shot prompting as asking someone to do a task with showing any examples.(directly giving the instructions to the model with example)
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()


client = OpenAI(
    api_key = "", 
    base_url = ""
)

SYSTEM_PROMPT = "Only answer coding related question, if user ask something other then coding say sorry "

response = client.chat.completions.create(
    model = "",
    messages= [
        # system prompt
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": "Hey can you tell me the joke"} #output sorry
    ]
)

print(response.choices[0].message.content)


