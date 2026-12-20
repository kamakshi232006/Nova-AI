"""Request and response models for persisted chat conversations."""

from typing import Any, Dict, List

from pydantic import BaseModel, Field


class ConversationWrite(BaseModel):
    """Conversation data submitted for creation or update."""

    messages: List[Dict[str, Any]] = Field(min_length=1, max_length=500)


class ConversationSummary(BaseModel):
    """Conversation metadata returned in the history list."""

    conversation_id: str
    title: str
    updated_at: str
    message_count: int


class ConversationRecord(ConversationSummary):
    """Persisted conversation including its message history."""

    messages: List[Dict[str, Any]]


class ConversationListResponse(BaseModel):
    """List of conversations for the current workspace."""

    conversations: List[ConversationSummary]
    total: int
