"""One FastAPI endpoint for Groq ticket intake."""

import logging
import os
from pathlib import Path
from typing import Literal

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from openai import APIConnectionError, APIStatusError, APITimeoutError, OpenAI, RateLimitError
from pydantic import BaseModel, ConfigDict, Field, ValidationError

from src.ticket_intake import InvalidModelOutput, MAX_INPUT_CHARS, intake_ticket, validate_ticket


app = FastAPI(title="Support Ticket Intake")
logger = logging.getLogger(__name__)


class TicketRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    message: str = Field(min_length=1, max_length=MAX_INPUT_CHARS)


class TicketResponse(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    summary: str | None = Field(max_length=500)
    category: Literal["billing", "technical", "account", "other"] | None
    urgency: Literal["low", "medium", "high"] | None
    workspace_id: str | None = Field(max_length=200)


def call_model(message: str) -> dict:
    load_dotenv(Path(__file__).resolve().parent.parent / ".env", override=False)
    settings = {}
    for name in ("GROQ_LLM_API_KEY", "GROQ_LLM_BASE_URL", "GROQ_LLM_MODEL"):
        value = os.getenv(name)
        if not value or not value.strip():
            raise HTTPException(status_code=503, detail=f"Missing configuration: {name}")
        settings[name] = value

    with OpenAI(
        api_key=settings["GROQ_LLM_API_KEY"],
        base_url=settings["GROQ_LLM_BASE_URL"],
    ) as client:
        return intake_ticket(message, client=client, model=settings["GROQ_LLM_MODEL"])


@app.post("/tickets/intake", response_model=TicketResponse)
def create_ticket(request: TicketRequest):
    if not request.message.strip():
        raise HTTPException(status_code=422, detail="message must not be blank.")

    try:
        ticket = validate_ticket(call_model(request.message))
        return TicketResponse.model_validate(ticket)
    except (InvalidModelOutput, ValidationError) as exc:
        raise HTTPException(status_code=502, detail="Model returned an invalid ticket.") from exc
    except APITimeoutError as exc:
        raise HTTPException(status_code=504, detail="Model request timed out.") from exc
    except RateLimitError as exc:
        raise HTTPException(status_code=503, detail="Model rate limit reached. Try again later.") from exc
    except APIConnectionError as exc:
        raise HTTPException(status_code=503, detail="Model service is unavailable.") from exc
    except APIStatusError as exc:
        raise HTTPException(status_code=502, detail="Model service rejected the request.") from exc
    except HTTPException:
        raise
    except Exception as exc:
        logger.error("Unexpected ticket-intake failure: %s", type(exc).__name__)
        raise HTTPException(status_code=500, detail="Ticket intake failed unexpectedly.") from exc
