import json
import unittest
from unittest.mock import patch

import httpx2
from openai import APITimeoutError, BadRequestError, OpenAI, RateLimitError

from src.ticket_intake import (
    InvalidModelOutput,
    MAX_INPUT_CHARS,
    REQUEST_TIMEOUT_SECONDS,
    TICKET_SCHEMA,
    intake_ticket,
)


MODEL = "openai/gpt-oss-120b"
VALID_TICKET = {
    "summary": "Charged twice.",
    "category": "billing",
    "urgency": None,
    "workspace_id": None,
}


def completion(content, *, finish_reason="stop", refusal=None):
    return httpx2.Response(200, json={
        "id": "synthetic-completion",
        "object": "chat.completion",
        "created": 0,
        "model": MODEL,
        "choices": [{
            "index": 0,
            "finish_reason": finish_reason,
            "message": {"role": "assistant", "content": content, "refusal": refusal},
        }],
    })


class TicketIntakeTests(unittest.TestCase):
    def setUp(self):
        self.requests = []
        self.reply = lambda request: completion(json.dumps(VALID_TICKET))

        def handle(request):
            self.requests.append(request)
            return self.reply(request)

        self.client = OpenAI(
            api_key="synthetic-test-key",
            base_url="https://groq.invalid/openai/v1",
            http_client=httpx2.Client(transport=httpx2.MockTransport(handle)),
            max_retries=0,
        )
        self.addCleanup(self.client.close)
        # Preserve the SDK retry loop while eliminating real waits.
        sleeper = patch("openai._base_client.time.sleep")
        self.sleep = sleeper.start()
        self.addCleanup(sleeper.stop)

    def intake(self, message="I was charged twice."):
        return intake_ticket(message, client=self.client, model=MODEL)

    def test_valid_ticket_preserves_nulls_and_sets_request_options(self):
        self.assertEqual(self.intake(), VALID_TICKET)
        request = self.requests[0]
        body = json.loads(request.content)
        self.assertEqual(body["model"], MODEL)
        self.assertEqual(body["response_format"]["json_schema"]["schema"], TICKET_SCHEMA)
        self.assertTrue(body["response_format"]["json_schema"]["strict"])
        for phase in ("connect", "read", "write", "pool"):
            self.assertEqual(request.extensions["timeout"][phase], REQUEST_TIMEOUT_SECONDS)

    def test_empty_or_invalid_input_never_calls_api(self):
        for message in ("", "   \n", None, 123, "x" * (MAX_INPUT_CHARS + 1)):
            with self.subTest(message_type=type(message).__name__):
                with self.assertRaises(ValueError):
                    self.intake(message)
        self.assertEqual(self.requests, [])

    def test_input_at_length_limit_is_accepted(self):
        self.assertEqual(self.intake("x" * MAX_INPUT_CHARS), VALID_TICKET)

    def test_rate_limit_retries_then_succeeds(self):
        def reply(request):
            if len(self.requests) < 3:
                return httpx2.Response(429, headers={"retry-after": "1"}, json={
                    "error": {"message": "Synthetic rate limit", "type": "rate_limit_error"}
                })
            return completion(json.dumps(VALID_TICKET))

        self.reply = reply
        self.assertEqual(self.intake(), VALID_TICKET)
        self.assertEqual(len(self.requests), 3)
        self.assertEqual(self.sleep.call_count, 2)
        self.sleep.assert_called_with(1.0)

    def test_persistent_rate_limit_stops_after_three_attempts(self):
        self.reply = lambda request: httpx2.Response(429, json={
            "error": {"message": "Synthetic rate limit", "type": "rate_limit_error"}
        })
        with self.assertRaises(RateLimitError):
            self.intake()
        self.assertEqual(len(self.requests), 3)

    def test_transient_http_errors_retry(self):
        for status in (408, 409, 500, 503):
            with self.subTest(status=status):
                self.requests.clear()

                def reply(request):
                    if len(self.requests) == 1:
                        return httpx2.Response(status, json={"error": {"message": "Synthetic failure"}})
                    return completion(json.dumps(VALID_TICKET))

                self.reply = reply
                self.assertEqual(self.intake(), VALID_TICKET)
                self.assertEqual(len(self.requests), 2)

    def test_timeout_stops_after_three_attempts(self):
        def reply(request):
            raise httpx2.ReadTimeout("Synthetic timeout", request=request)

        self.reply = reply
        with self.assertRaises(APITimeoutError):
            self.intake()
        self.assertEqual(len(self.requests), 3)

    def test_bad_request_is_not_retried(self):
        self.reply = lambda request: httpx2.Response(400, json={
            "error": {"message": "Synthetic unsupported model"}
        })
        with self.assertRaises(BadRequestError):
            self.intake()
        self.assertEqual(len(self.requests), 1)

    def test_groq_generation_error_is_explicit(self):
        self.reply = lambda request: httpx2.Response(400, json={
            "error": {"message": "Synthetic invalid JSON", "code": "json_validate_failed"}
        })
        with self.assertRaises(InvalidModelOutput):
            self.intake()
        self.assertEqual(len(self.requests), 1)

    def test_malformed_output_is_not_retried(self):
        for content in ("{broken", "```json\n{}\n```", "", None):
            with self.subTest(content=content):
                self.requests.clear()
                self.reply = lambda request: completion(content)
                with self.assertRaises(InvalidModelOutput):
                    self.intake()
                self.assertEqual(len(self.requests), 1)

    def test_invalid_fields_are_rejected(self):
        invalid = [
            [],
            {},
            {**VALID_TICKET, "extra": "unexpected"},
            {**VALID_TICKET, "summary": 42},
            {**VALID_TICKET, "summary": " "},
            {**VALID_TICKET, "summary": "x" * 501},
            {**VALID_TICKET, "category": "sales"},
            {**VALID_TICKET, "urgency": "critical"},
            {**VALID_TICKET, "workspace_id": False},
            {**VALID_TICKET, "workspace_id": "x" * 201},
            {**VALID_TICKET, "workspace_id": "invented-id"},
        ]
        for ticket in invalid:
            with self.subTest(ticket=ticket):
                self.reply = lambda request: completion(json.dumps(ticket))
                with self.assertRaises(InvalidModelOutput):
                    self.intake()

    def test_workspace_id_is_preserved(self):
        ticket = {**VALID_TICKET, "workspace_id": "ws-123"}
        self.reply = lambda request: completion(json.dumps(ticket))
        self.assertEqual(self.intake("Workspace ID: ws-123. Charged twice."), ticket)

    def test_all_fields_can_be_null(self):
        ticket = dict.fromkeys(VALID_TICKET)
        self.reply = lambda request: completion(json.dumps(ticket))
        self.assertEqual(self.intake("Hello"), ticket)

    def test_incomplete_or_refused_output_is_rejected(self):
        for reason in ("length", "content_filter"):
            with self.subTest(reason=reason):
                self.reply = lambda request: completion(json.dumps(VALID_TICKET), finish_reason=reason)
                with self.assertRaises(InvalidModelOutput):
                    self.intake()
        self.reply = lambda request: completion(None, refusal="Synthetic refusal")
        with self.assertRaises(InvalidModelOutput):
            self.intake()

    def test_missing_choices_are_rejected(self):
        self.reply = lambda request: httpx2.Response(200, json={"choices": []})
        with self.assertRaises(InvalidModelOutput):
            self.intake()


if __name__ == "__main__":
    unittest.main()
