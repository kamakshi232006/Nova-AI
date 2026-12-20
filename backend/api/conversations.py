"""API endpoints for user chat history."""

from fastapi import APIRouter, Depends, HTTPException, status

from middleware.user_context import get_current_user_id
from models.conversation import (
    ConversationListResponse,
    ConversationRecord,
    ConversationWrite,
)
from services.conversation_store import (
    create_conversation,
    delete_conversation,
    get_conversation,
    list_conversations,
    update_conversation,
)

router = APIRouter(tags=["Conversations"])


@router.get(
    "/conversations",
    response_model=ConversationListResponse,
    summary="List saved conversations",
)
async def get_conversations(
    user_id: str = Depends(get_current_user_id),
) -> ConversationListResponse:
    conversations = list_conversations(user_id)
    return ConversationListResponse(
        conversations=conversations,
        total=len(conversations),
    )


@router.post(
    "/conversations",
    response_model=ConversationRecord,
    status_code=status.HTTP_201_CREATED,
    summary="Create a saved conversation",
)
async def post_conversation(
    request: ConversationWrite,
    user_id: str = Depends(get_current_user_id),
) -> ConversationRecord:
    conversation = create_conversation(user_id, request.messages)
    if conversation is None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=(
                "Conversation limit reached. Delete an older conversation "
                "to save a new one."
            ),
        )
    return conversation


@router.get(
    "/conversations/{conversation_id}",
    response_model=ConversationRecord,
    summary="Get a saved conversation",
)
async def get_saved_conversation(
    conversation_id: str,
    user_id: str = Depends(get_current_user_id),
) -> ConversationRecord:
    conversation = get_conversation(user_id, conversation_id)
    if conversation is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Conversation not found.",
        )
    return conversation


@router.put(
    "/conversations/{conversation_id}",
    response_model=ConversationRecord,
    summary="Update a saved conversation",
)
async def put_conversation(
    conversation_id: str,
    request: ConversationWrite,
    user_id: str = Depends(get_current_user_id),
) -> ConversationRecord:
    conversation = update_conversation(
        user_id, conversation_id, request.messages
    )
    if conversation is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Conversation not found.",
        )
    return conversation


@router.delete(
    "/conversations/{conversation_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete a saved conversation",
)
async def remove_conversation(
    conversation_id: str,
    user_id: str = Depends(get_current_user_id),
) -> None:
    if not delete_conversation(user_id, conversation_id):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Conversation not found.",
        )
