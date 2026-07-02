from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

# client = OpenAI()

# if you want to use locally olama as i don't have credits

from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)