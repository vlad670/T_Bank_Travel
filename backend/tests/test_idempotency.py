from uuid import uuid4

from fastapi.testclient import TestClient

from app.main import create_app


def test_idempotency_key_replays_response() -> None:
    client = TestClient(create_app())
    headers = {"Idempotency-Key": str(uuid4())}
    payload = {"title": "Алтай 2026", "currency": "RUB"}

    first = client.post("/api/v1/trips", json=payload, headers=headers)
    second = client.post("/api/v1/trips", json=payload, headers=headers)

    assert first.status_code == 201
    assert second.status_code == 201
    assert first.json()["id"] == second.json()["id"]
    assert second.headers.get("X-Idempotency-Replayed") == "true"
