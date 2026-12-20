"""Tests for persisted conversation history endpoints."""

from fastapi.testclient import TestClient

from app.main import app
from config.settings import settings

client = TestClient(app)


def test_conversation_lifecycle_and_user_isolation(tmp_path, monkeypatch):
    monkeypatch.setattr(settings, "CONVERSATIONS_DIR", str(tmp_path))
    headers = {"X-User-ID": "conversation-owner"}
    messages = [
        {
            "id": "user-1",
            "sender": "user",
            "text": "Summarize my notes",
            "timestamp": "10:00 AM",
        }
    ]

    created = client.post(
        "/api/v1/conversations", json={"messages": messages}, headers=headers
    )
    assert created.status_code == 201
    record = created.json()
    conversation_id = record["conversation_id"]
    assert record["title"] == "Summarize my notes"

    assert (
        client.get(
            "/api/v1/conversations", headers={"X-User-ID": "another-owner"}
        ).json()["total"]
        == 0
    )
    assert (
        client.get(
            f"/api/v1/conversations/{conversation_id}",
            headers={"X-User-ID": "another-owner"},
        ).status_code
        == 404
    )

    updated_messages = messages + [
        {
            "id": "assistant-1",
            "sender": "assistant",
            "text": "Here is the summary.",
            "timestamp": "10:01 AM",
        }
    ]
    updated = client.put(
        f"/api/v1/conversations/{conversation_id}",
        json={"messages": updated_messages},
        headers=headers,
    )
    assert updated.status_code == 200
    assert updated.json()["message_count"] == 2
    assert client.get(
        f"/api/v1/conversations/{conversation_id}", headers=headers
    ).json()["messages"] == updated_messages

    deleted = client.delete(
        f"/api/v1/conversations/{conversation_id}", headers=headers
    )
    assert deleted.status_code == 204
    assert (
        client.get(
            f"/api/v1/conversations/{conversation_id}", headers=headers
        ).status_code
        == 404
    )


def test_conversation_limit_requires_deletion(tmp_path, monkeypatch):
    monkeypatch.setattr(settings, "CONVERSATIONS_DIR", str(tmp_path))
    monkeypatch.setattr(settings, "MAX_USER_CONVERSATIONS", 1)
    headers = {"X-User-ID": "limited-owner"}
    payload = {
        "messages": [
            {
                "id": "user-1",
                "sender": "user",
                "text": "First chat",
                "timestamp": "10:00 AM",
            }
        ]
    }

    created = client.post(
        "/api/v1/conversations", json=payload, headers=headers
    )
    assert created.status_code == 201
    full = client.post("/api/v1/conversations", json=payload, headers=headers)
    assert full.status_code == 409
    assert "Delete an older conversation" in full.json()["detail"]
