import unittest
from unittest.mock import patch

import httpx2
from fastapi.testclient import TestClient
from openai import APIConnectionError, APIStatusError, APITimeoutError, RateLimitError

from src.api import app, call_model
from src.ticket_intake import InvalidModelOutput, MAX_INPUT_CHARS


TICKET = {
    "summary": "Charged twice.",
    "category": "billing",
    "urgency": None,
    "workspace_id": None,
}


class TicketEndpointTests(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)
        self.addCleanup(self.client.close)
        patcher = patch("src.api.call_model", return_value=TICKET.copy())
        self.call_model = patcher.start()
        self.addCleanup(patcher.stop)

    def test_success_returns_validated_ticket_and_nulls(self):
        response = self.client.post("/tickets/intake", json={"message": "Charged twice."})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), TICKET)
        self.call_model.assert_called_once_with("Charged twice.")

    def test_invalid_requests_do_not_call_model(self):
        invalid = [
            {}, [], {"message": None}, {"message": 12}, {"message": ""},
            {"message": " \n"}, {"message": "hello", "extra": True},
            {"message": "x" * (MAX_INPUT_CHARS + 1)},
        ]
        for payload in invalid:
            with self.subTest(payload_type=type(payload).__name__):
                response = self.client.post("/tickets/intake", json=payload)
                self.assertEqual(response.status_code, 422)
        self.call_model.assert_not_called()

    def test_malformed_json_does_not_call_model(self):
        response = self.client.post(
            "/tickets/intake", content="{broken", headers={"Content-Type": "application/json"}
        )
        self.assertEqual(response.status_code, 422)
        self.call_model.assert_not_called()

    def test_invalid_response_is_rejected(self):
        invalid = [
            {}, {**TICKET, "category": "invented"}, {**TICKET, "extra": True},
            {**TICKET, "summary": " "}, {**TICKET, "urgency": 2},
        ]
        for ticket in invalid:
            with self.subTest(ticket=ticket):
                self.call_model.return_value = ticket
                response = self.client.post("/tickets/intake", json={"message": "Charged twice."})
                self.assertEqual(response.status_code, 502)
                self.assertEqual(response.json(), {"detail": "Model returned an invalid ticket."})

    def test_model_failures_have_safe_http_errors(self):
        request = httpx2.Request("POST", "https://groq.invalid/openai/v1/chat/completions")
        failures = [
            (InvalidModelOutput("sensitive model output"), 502),
            (APITimeoutError(request=request), 504),
            (APIConnectionError(request=request), 503),
            (RateLimitError("secret upstream body", response=httpx2.Response(429, request=request), body=None), 503),
            (APIStatusError("secret upstream body", response=httpx2.Response(401, request=request), body=None), 502),
        ]
        for error, expected in failures:
            with self.subTest(error_type=type(error).__name__):
                self.call_model.side_effect = error
                response = self.client.post("/tickets/intake", json={"message": "Charged twice."})
                self.assertEqual(response.status_code, expected)
                self.assertNotIn("secret", response.text)
                self.assertNotIn("sensitive", response.text)

    def test_missing_configuration_is_explicit(self):
        self.call_model.side_effect = call_model
        with patch("src.api.load_dotenv"), patch.dict("os.environ", {}, clear=True):
            response = self.client.post("/tickets/intake", json={"message": "Charged twice."})
        self.assertEqual(response.status_code, 503)
        self.assertEqual(response.json(), {"detail": "Missing configuration: GROQ_LLM_API_KEY"})

    def test_unexpected_error_is_logged_without_sensitive_details(self):
        self.call_model.side_effect = RuntimeError("secret customer data")
        with self.assertLogs("src.api", level="ERROR") as logs:
            response = self.client.post("/tickets/intake", json={"message": "Charged twice."})
        self.assertEqual(response.status_code, 500)
        self.assertNotIn("secret", response.text)
        self.assertNotIn("secret", "".join(logs.output))

    def test_docs_describe_the_endpoint(self):
        self.assertEqual(self.client.get("/docs").status_code, 200)
        schema = self.client.get("/openapi.json").json()
        self.assertIn("post", schema["paths"]["/tickets/intake"])
        response_fields = schema["components"]["schemas"]["TicketResponse"]["required"]
        self.assertEqual(set(response_fields), set(TICKET))


if __name__ == "__main__":
    unittest.main()
