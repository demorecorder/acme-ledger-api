from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health_endpoint() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"
    assert body["service"] == "acme-ledger-api"


def test_ledger_summary() -> None:
    response = client.get("/api/v1/ledger/summary")
    assert response.status_code == 200
    body = response.json()
    assert body["entry_count"] >= 2
    assert body["total_amount_cents"] >= 61400
    assert body["tenant"] == "acme-sandbox.example.internal"


def test_create_ledger_entry() -> None:
    response = client.post(
        "/api/v1/ledger/entries",
        json={"account_id": "acct-sandbox-300", "amount_cents": 2500, "currency": "USD"},
    )
    assert response.status_code == 201
    body = response.json()
    assert body["account_id"] == "acct-sandbox-300"
    assert body["amount_cents"] == 2500
