# zero shot prompting
# Think of zero-shot prompting as asking someone to do a task without showing any examples.(directly giving the instructions to the model)from dotenv import load_dotenv
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()


client = OpenAI(
    api_key = "", 
    base_url = ""
)


#output structure with few shot prompting

SYSTEM_PROMPT = """ 
"Only answer coding related question, if user ask something other then coding say sorry "

Rule: 
- Strictly follow the output in JSON format 

Output format:
{{
    "code": "string" or None, 
    "isCodingQuestion": boolean
}}

# Examples:
# Q: can you explain the a+b whole square?
# A: Sorry

Examples:
Q: can you explain the a+b whole square?
A: {{"code": null, isCodingQuestion": false}}

"""

response = client.chat.completions.create(
    model = "",
    messages= [
        # system prompt
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": "Hey can you tell me the joke"} #output sorry
    ]
)

print(response.choices[0].message.content)


