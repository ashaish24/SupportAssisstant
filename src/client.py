import os
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(Path(__file__).resolve().parent.parent / ".env", override=True)

client = OpenAI(
    api_key=os.getenv("GROQ_LLM_API_KEY"),
    base_url=os.getenv("GROQ_LLM_BASE_URL"),
)
MODEL = os.getenv("GROQ_LLM_MODEL")
