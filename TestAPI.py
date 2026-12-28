from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()  # Reads your .env file before OpenAI() starts
client = OpenAI()

response = client.responses.create(
    model="gpt-6.2-astra",
    input="Write a one-sentence bedtime story about a unicorn.",
)

print(response.output_text)
