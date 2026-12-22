
from fastapi.testclient import TestClient
import main

client = TestClient(main.app)


# TEST 1: Successful ticket summarization
def test_successful_summary():

    response = client.post(
        "/summarize-ticket",
        json={
            "ticket_id": "TKT101",
            "text": "I cannot log into my account. "
                    "Password reset is not working."
        }
    )

    assert response.status_code == 200
    assert response.json()["ticket_id"] == "TKT101"
    assert response.json()["source"] == "llm"


# TEST 2: Invalid LLM JSON
def test_invalid_llm_json(monkeypatch):

    monkeypatch.setattr(
        main,
        "call_llm",
        lambda prompt: "This is not valid JSON"
    )

    response = client.post(
        "/summarize-ticket",
        json={
            "ticket_id": "TKT102",
            "text": "Customer cannot access the payment portal."
        }
    )

    assert response.status_code == 200
    assert response.json()["source"] == "fallback"


# TEST 3: Invalid LLM priority
def test_invalid_priority(monkeypatch):

    monkeypatch.setattr(
        main,
        "call_llm",
        lambda prompt: """
        {
            "summary": "Payment failed",
            "category": "Payment",
            "priority": "Urgent",
            "action_items": ["Check transaction"]
        }
        """
    )

    response = client.post(
        "/summarize-ticket",
        json={
            "ticket_id": "TKT103",
            "text": "My payment was deducted but the order failed."
        }
    )

    assert response.status_code == 200
    assert response.json()["source"] == "fallback"


# TEST 4: Invalid request
def test_empty_ticket_text():

    response = client.post(
        "/summarize-ticket",
        json={
            "ticket_id": "TKT104",
            "text": ""
        }
    )

    assert response.status_code == 422
