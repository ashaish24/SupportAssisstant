# Import built-in Python tools for reading JSON files, reading OS variables, pausing, and handling file paths
import json
import os
import time
from pathlib import Path

# Import the helper that reads your .env file and the client that talks to Groq
from dotenv import load_dotenv
from openai import OpenAI

# Find the main project folder (one level up from src/) and load your .env file
ROOT_DIR = Path(__file__).resolve().parent.parent
load_dotenv(ROOT_DIR / ".env", override=True)

# Create the AI client using your GROQ_ prefixed variables from .env
client = OpenAI(
    api_key=os.getenv("GROQ_LLM_API_KEY"),
    base_url=os.getenv("GROQ_LLM_BASE_URL"),
)

# Read your Groq model name from .env
MODEL = os.getenv("GROQ_LLM_MODEL")


def ask_assistant(customer_message: str) -> str:
    """Sends one customer message to the AI model and returns its text reply."""
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            # Give the AI its role and personality instructions
            {
                "role": "system",
                "content": "You are a helpful support assistant for a software company.",
            },
            # Pass the actual customer ticket message
            {"role": "user", "content": customer_message},
        ],
        # Low temperature (0.2) makes the AI more focused and less random
        temperature=0.2,
    )
    # Extract and return just the text reply from the API's response object
    return response.choices[0].message.content


def main():
    # Point to your JSON file and load all 20 tickets into a Python list
    tickets_path = ROOT_DIR / "data" / "baseline_tickets.json"
    tickets = json.loads(tickets_path.read_text(encoding="utf-8"))

    # Create an outputs/ folder if it does not exist yet
    output_dir = ROOT_DIR / "outputs"
    output_dir.mkdir(exist_ok=True)

    # Set the path where we will save the final Markdown report
    report_path = output_dir / "baseline_results.md"

    # Start a list of text lines that will form our Markdown report
    report_lines = [
        "# Week 1 Baseline Test Results\n\n",
        f"- **Model used:** `{MODEL}`\n",
        "- **Labels:** `PASS`, `HALLUCINATION`, `SKIPPED_CLARIFICATION`, `FALSE_CAPABILITY`\n\n",
        "---\n\n",
    ]

    # Loop through each of the 20 tickets one by one
    for ticket in tickets:
        # Print progress in your terminal so you know the script is working
        print(f"Testing {ticket['id']} ({ticket['category']})...")

        # Send the ticket's message to the AI and save the reply
        ai_reply = ask_assistant(ticket["message"])

        # Add the ticket details, expected behavior, and AI reply to our report
        report_lines.append(f"## {ticket['id']} — {ticket['category']}\n")
        report_lines.append(f"- **Customer Message:** {ticket['message']}\n")
        report_lines.append(f"- **Expected Behavior:** {ticket['expected_behavior']}\n")
        report_lines.append(f"- **Assistant Reply:**\n\n{ai_reply}\n\n")

        # Add blank placeholders for you to fill in after reading the reply
        report_lines.append("- **Your Label:** `[WRITE LABEL HERE]`\n")
        report_lines.append("- **Your Notes:** `[WRITE NOTES HERE]`\n\n")
        report_lines.append("---\n\n")

        # Wait 2 seconds between tickets so we don't hit free-tier speed limits
        time.sleep(2)

    # Write all collected lines into outputs/baseline_results.md
    report_path.write_text("".join(report_lines), encoding="utf-8")
    print(f"\nFinished! Open {report_path} to read and label your results.")


# Only run main() when this file is executed directly
if __name__ == "__main__":
    main()
