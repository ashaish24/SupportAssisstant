# Groq ticket intake

This feature uses the existing OpenAI SDK with Groq's compatible API. It does not use Claude or change the Week 1 baseline.

## Output contract

```json
{
  "summary": null,
  "category": null,
  "urgency": null,
  "workspace_id": null
}
```

All four keys are required. Missing or unclear facts use JSON `null`, represented by Python `None`. `category` accepts `billing`, `technical`, `account`, or `other`. `urgency` accepts `low`, `medium`, or `high`. Both also accept null. Summaries have a 500-character limit; workspace IDs have a 200-character limit. Unknown keys, wrong types, blank strings, and invalid enum values are rejected.

The model must not invent workspace IDs or assign default urgency. Code additionally checks that any workspace ID occurs in the input. Schema validation cannot establish whether a summary or classification is factually correct; evaluate extraction quality separately with representative tickets.

## Run

Use Python through the existing `py` launcher. Install the pinned dependencies once:

```powershell
py -m pip install -r requirements.txt
```

FastAPI validates HTTP requests and responses. Uvicorn runs the server. The OpenAI SDK connects to Groq; its `httpx2` dependency is also used by synthetic tests.

Set these environment variables, or use the existing root `.env` file:

```text
GROQ_LLM_API_KEY=<your Groq API key>
GROQ_LLM_BASE_URL=https://api.groq.com/openai/v1
GROQ_LLM_MODEL=openai/gpt-oss-120b
```

Existing process environment variables take precedence over `.env`. Never commit credentials.

```powershell
py src/ticket_intake.py "Workspace ID: ws-123. I was billed twice."
```

This command makes a real Groq request. It prints the validated JSON on success, or exits with status 1 and an error on stderr. It never prints API response bodies or credentials in error messages.

To call from Python:

```python
from src.ticket_intake import intake_ticket

ticket = intake_ticket(customer_message, client=client, model=model)
```

Supply your existing configured OpenAI client and Groq model name. The function applies its own timeout and retry settings. It does not load environment variables or make requests at import time.

## Failure behavior

- Input must be a nonblank string of at most 10,000 characters. Invalid input raises `ValueError` before any network request.
- Every network operation has a 20-second timeout. This is a transport timeout, not a total wall-clock deadline; retries and backoff can extend total duration.
- The SDK handles transient connection errors, timeouts, HTTP 408, 409, 429, and 5xx errors with at most two retries, for three attempts total. It applies backoff and supported retry headers. There is no additional retry loop.
- Exhausted network failures retain SDK exception types such as `APITimeoutError` and `RateLimitError`. Other HTTP failures retain `APIStatusError` subclasses. Authentication and ordinary validation errors are not retried.
- Malformed JSON, invalid fields, refusals, incomplete responses, and Groq's `json_validate_failed` error raise `InvalidModelOutput`. These failures are not retried or repaired silently.
- Strict JSON Schema requires a supported Groq model. Unsupported configurations fail explicitly; the function does not silently downgrade to weaker JSON mode.

The customer message remains a user message; extraction rules remain in the system message. No tools or ticket actions are provided. This reduces the consequences of prompt injection, but does not guarantee extraction accuracy.

## Local POST endpoint

From the project root, start FastAPI with Uvicorn:

```powershell
py -m uvicorn src.api:app --reload
```

The server listens on `127.0.0.1:8000`. Open `http://127.0.0.1:8000/docs` to try the POST endpoint in the browser: expand `POST /tickets/intake`, select **Try it out**, enter a message, and select **Execute**. This makes a real Groq request. Use `--port 8001` to select another port. Stop with Ctrl+C. The app uses the same three Groq environment variables as the command-line intake tool.

In another terminal, send a request:

```powershell
$ticketBody = @{ message = "Workspace ID: ws-123. I was billed twice." } | ConvertTo-Json
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/tickets/intake -ContentType "application/json" -Body $ticketBody
```

This makes a real Groq request. The JSON body must contain exactly one `message` string, with 1–10,000 characters and at least one non-whitespace character. FastAPI handles JSON parsing and request validation. The response is the validated four-field ticket; unknown fields, missing fields, and invalid values from the model are rejected. Existing model timeouts and bounded retries remain in effect. The previous custom HTTP body-size and body-read-timeout handling has been removed with the standard-library server.

| HTTP status | Meaning |
| --- | --- |
| 200 | Valid ticket, with nulls preserved |
| 404 / 405 | Unknown route / use POST |
| 422 | Invalid request fields or malformed JSON |
| 502 | Invalid model output or other upstream HTTP failure |
| 503 | Missing Groq configuration, upstream rate limit, or connection failure |
| 504 | Model timeout after bounded retries |
| 500 | Unexpected internal failure |

Application errors use FastAPI's `{"detail": "safe description"}` format; request validation errors include a list of validation details. Model error responses omit credentials and upstream response bodies. Unexpected errors log only their exception class. The server provides no authentication or production traffic controls; keep it local. External publication remains skipped at the user's request.

## Synthetic tests

From the project root:

```powershell
py -m unittest discover -s tests -v
```

Intake tests run the actual SDK against an in-memory HTTP transport with a fake key. Endpoint tests use FastAPI's TestClient and mock the model call. Tests make no external requests and do not need credentials. Retry sleeps are patched out. Coverage includes valid and null fields, empty and oversized inputs, rate limits, retry exhaustion, transient HTTP failures, timeouts, malformed JSON, invalid fields, incomplete responses, refusals, and API documentation.

References: [Groq structured outputs](https://console.groq.com/docs/structured-outputs), [OpenAI Python SDK](https://github.com/openai/openai-python), [FastAPI first steps](https://fastapi.tiangolo.com/tutorial/first-steps/).
