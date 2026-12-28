import os
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(Path(__file__).resolve().parent.parent / ".env", override=True)

client = OpenAI(
    api_key=os.getenv("GROQ_LLM_API_KEY"),
    base_url=os.getenv("GROQ_LLM_BASE_URL"),
)

print("Request URL:", str(client.base_url) + "chat/completions")

response = client.chat.completions.create(
    model=os.getenv("GROQ_LLM_MODEL"),
    messages=[{"role": "user", "content": "Say OK"}],
)

print("Result:", response.choices[0].message.content)
