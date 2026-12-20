"""File-backed storage for user chat conversations."""

import json
import os
import re
import threading
import uuid
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

from config.settings import settings
from models.conversation import ConversationRecord, ConversationSummary

_store_lock = threading.RLock()
_CONVERSATION_ID_PATTERN = re.compile(
    r"^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$"
)


def _user_directory(user_id: str) -> str:
    safe_user_id = "".join(
        character
        for character in user_id
        if character.isalnum() or character in ("-", "_")
    )
    if not safe_user_id:
        safe_user_id = "default_user"
    return os.path.join(settings.CONVERSATIONS_DIR, safe_user_id)


def _conversation_path(user_id: str, conversation_id: str) -> Optional[str]:
    if not _CONVERSATION_ID_PATTERN.fullmatch(conversation_id.lower()):
        return None
    return os.path.join(_user_directory(user_id), f"{conversation_id}.json")


def _record_from_data(data: Dict[str, Any]) -> ConversationRecord:
    return ConversationRecord.model_validate(data)


def _list_records(user_id: str) -> List[ConversationRecord]:
    directory = _user_directory(user_id)
    if not os.path.isdir(directory):
        return []

    records: List[ConversationRecord] = []
    for filename in os.listdir(directory):
        if not filename.endswith(".json"):
            continue
        path = os.path.join(directory, filename)
        try:
            with open(path, "r", encoding="utf-8") as file:
                records.append(_record_from_data(json.load(file)))
        except (OSError, ValueError):
            continue
    return sorted(records, key=lambda record: record.updated_at, reverse=True)


def list_conversations(user_id: str) -> List[ConversationSummary]:
    """Return conversation summaries newest first."""
    with _store_lock:
        return [
            ConversationSummary(
                conversation_id=record.conversation_id,
                title=record.title,
                updated_at=record.updated_at,
                message_count=record.message_count,
            )
            for record in _list_records(user_id)
        ]


def get_conversation(
    user_id: str, conversation_id: str
) -> Optional[ConversationRecord]:
    """Return a conversation if it belongs to the current user."""
    path = _conversation_path(user_id, conversation_id)
    if not path or not os.path.isfile(path):
        return None
    with _store_lock:
        try:
            with open(path, "r", encoding="utf-8") as file:
                return _record_from_data(json.load(file))
        except (OSError, ValueError):
            return None


def _conversation_title(messages: List[Dict[str, Any]]) -> str:
    for message in messages:
        if message.get("sender") == "user" and isinstance(
            message.get("text"), str
        ):
            title = " ".join(message["text"].split())
            if title:
                return title[:80]
    return "New conversation"


def _save_record(record: ConversationRecord, path: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    temporary_path = f"{path}.{uuid.uuid4().hex}.tmp"
    try:
        with open(temporary_path, "w", encoding="utf-8") as file:
            json.dump(record.model_dump(), file, ensure_ascii=False)
        os.replace(temporary_path, path)
    finally:
        if os.path.exists(temporary_path):
            os.remove(temporary_path)


def create_conversation(
    user_id: str, messages: List[Dict[str, Any]]
) -> Optional[ConversationRecord]:
    """Create a conversation, returning None when the user's history is full."""
    with _store_lock:
        if len(_list_records(user_id)) >= settings.MAX_USER_CONVERSATIONS:
            return None

        conversation_id = str(uuid.uuid4())
        record = ConversationRecord(
            conversation_id=conversation_id,
            title=_conversation_title(messages),
            updated_at=datetime.now(timezone.utc).isoformat(),
            message_count=len(messages),
            messages=messages,
        )
        path = _conversation_path(user_id, conversation_id)
        if path is None:
            raise RuntimeError("Could not create a valid conversation identifier.")
        _save_record(record, path)
        return record


def update_conversation(
    user_id: str, conversation_id: str, messages: List[Dict[str, Any]]
) -> Optional[ConversationRecord]:
    """Replace the message history for an existing conversation."""
    path = _conversation_path(user_id, conversation_id)
    if not path:
        return None
    with _store_lock:
        if not os.path.isfile(path):
            return None
        record = ConversationRecord(
            conversation_id=conversation_id,
            title=_conversation_title(messages),
            updated_at=datetime.now(timezone.utc).isoformat(),
            message_count=len(messages),
            messages=messages,
        )
        _save_record(record, path)
        return record


def delete_conversation(user_id: str, conversation_id: str) -> bool:
    """Delete one conversation belonging to the current user."""
    path = _conversation_path(user_id, conversation_id)
    if not path:
        return False
    with _store_lock:
        if not os.path.isfile(path):
            return False
        os.remove(path)
        return True
