# Support Assistant

A Python learning project that turns a customer support message into a validated JSON ticket using Groq and FastAPI.

The project started with a 20-ticket evaluation of a basic support assistant. The current feature extracts structured information instead of attempting account changes, refunds, or other support actions.

## What it does

- Accepts a customer message through `POST /tickets/intake`.
- Extracts a summary, category, urgency, and workspace ID.
- Uses JSON `null` when information is missing or unclear.
- Validates request fields and model output.
- Applies a 20-second transport timeout and at most two retries for transient model API failures.
- Returns explicit HTTP errors for invalid input, invalid model output, rate limits, and connection failures.

FastAPI handles the HTTP API and interactive documentation. Uvicorn runs the server. The OpenAI Python SDK connects to Groq's compatible API; model requests go to Groq.

## Setup

The project was tested on Windows with Python 3.15.2. The commands below use PowerShell and the Python `py` launcher.

From the project root, install dependencies:

```powershell
py -m pip install -r requirements.txt
```

Create a file named `.env` in the project root with these settings:

```dotenv
GROQ_LLM_API_KEY=replace_with_your_groq_api_key
GROQ_LLM_BASE_URL=https://api.groq.com/openai/v1
GROQ_LLM_MODEL=openai/gpt-oss-120b
```

Use your own Groq API key. Never commit `.env` or real credentials. The existing `.gitignore` excludes `.env` files. You can also set these variables in your process environment; those values take precedence over `.env` in the ticket-intake API.

The configured model must support Groq's strict JSON Schema output mode. Live requests use your Groq account and are subject to its usage limits.

## Run the API

```powershell
py -m uvicorn src.api:app --reload
```

Open [the local API documentation](http://127.0.0.1:8000/docs) in your browser:

1. Expand **POST /tickets/intake**.
2. Click **Try it out**.
3. Enter this request body:

   ```json
   {"message": "Workspace ID: ws-123. I was billed twice."}
   ```

4. Click **Execute** and inspect **Server response**.

A manual test of this request returned HTTP `200` with:

```json
{
  "summary": "Customer was billed twice.",
  "category": "billing",
  "urgency": null,
  "workspace_id": "ws-123"
}
```

Summary wording may vary. This example confirms one successful live request, not overall extraction accuracy.

You can also send the same request from a second PowerShell terminal:

```powershell
$body = @{ message = "Workspace ID: ws-123. I was billed twice." } | ConvertTo-Json
Invoke-RestMethod -Method Post -Uri "http://127.0.0.1:8000/tickets/intake" -ContentType "application/json" -Body $body
```

Stop the server with Ctrl+C.

## Input and output

The request must contain exactly one `message` string. It must contain non-whitespace text and must not exceed 10,000 characters.

All four response fields are required, but each may be `null`:

| Field | Accepted value |
| --- | --- |
| `summary` | A nonblank string of at most 500 characters, or `null` |
| `category` | `billing`, `technical`, `account`, `other`, or `null` |
| `urgency` | `low`, `medium`, `high`, or `null` |
| `workspace_id` | A nonblank string of at most 200 characters, or `null` |

Unknown fields and invalid values are rejected. A non-null workspace ID must occur in the customer message. Schema validation does not guarantee that a summary or classification is factually correct.

## Error responses

| HTTP status | Meaning |
| --- | --- |
| `422` | Invalid request fields or malformed JSON |
| `502` | Invalid model output or another upstream HTTP failure |
| `503` | Missing Groq configuration, upstream rate limit, or connection failure |
| `504` | Model request timed out after bounded retries |
| `500` | Unexpected internal failure |

Application errors return a `detail` message. FastAPI request validation errors return a list of validation details. Model error responses do not include upstream response bodies or API keys.

The 20-second timeout applies to transport operations, not the entire request. Retries and backoff can increase total duration. Invalid model output is rejected without a repair loop.

## Run tests

```powershell
py -m unittest discover -s tests -v
```

The last verified run passed all 23 tests. They cover empty and oversized input, null fields, invalid fields, malformed model output, refusals, rate limits, retry exhaustion, timeouts, API error mapping, and API documentation.

Tests use simulated responses and do not require credentials or make external model requests.

## Project files

| Path | Purpose |
| --- | --- |
| `src/api.py` | FastAPI request and response models, POST endpoint, and HTTP error handling |
| `src/ticket_intake.py` | Groq model call, JSON schema, validation, timeout, and retry settings |
| `tests/test_api.py` | API tests with simulated model calls |
| `tests/test_ticket_intake.py` | Intake tests using an in-memory HTTP transport |
| `data/baseline_tickets.json` | Original 20 synthetic evaluation tickets |
| `src/run_baseline.py` | Original assistant evaluation runner |
| `outputs/baseline_results.md` | Saved baseline replies, labels, and review notes |
| `docs/ticket_intake.md` | Detailed intake behavior and command-line usage |
| `requirements.txt` | Pinned Python dependencies |

The baseline runner makes live model requests and overwrites `outputs/baseline_results.md`, including its review labels. Preserve that report before rerunning the baseline.

## Current scope

This is a local learning project with one POST endpoint and interactive API documentation. It does not store tickets, perform account actions, or provide a separate frontend. It has no authentication or production traffic controls. Keep the server local until those deployment requirements are addressed.

The source code, tests, and sample results can be shared on GitHub without hosting a live service. No external deployment is configured.
