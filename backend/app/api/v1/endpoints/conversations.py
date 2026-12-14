from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.db.models.conversation import Conversation
from app.db.models.message import Message
from app.schemas.conversation import (
    ConversationCreate,
    ConversationResponse,
    ConversationUpdate,
    MessageCreate,
    MessageResponse,
)
from app.schemas.common import APIErrorResponse

router = APIRouter()


# CREATE CONVERSATION
@router.post(
    "/",
    response_model=ConversationResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_conversation(
    conversation: ConversationCreate,
    db: Session = Depends(get_db),
):
    db_conversation = Conversation(**conversation.model_dump())

    db.add(db_conversation)
    db.commit()
    db.refresh(db_conversation)

    return db_conversation


# GET ALL CONVERSATIONS
@router.get("/", response_model=list[ConversationResponse])
def get_conversations(db: Session = Depends(get_db)):
    stmt = select(Conversation)
    conversations = db.scalars(stmt).all()

    return conversations


# GET ONE CONVERSATION
# @router.get("/{conversation_id}", response_model=ConversationResponse)
@router.get("/{conversation_id}", response_model=ConversationResponse,
responses={404: {"model": APIErrorResponse}})
def get_conversation(
    conversation_id: int,
    db: Session = Depends(get_db),
):
    conversation = db.get(Conversation, conversation_id)

    if conversation is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Conversation with id {conversation_id} not found",
        )

    return conversation


# UPDATE CONVERSATION
@router.patch(
    "/{conversation_id}",
    response_model=ConversationResponse,
    responses={404: {"model": APIErrorResponse}},    
)
def update_conversation(
    conversation_id: int,
    conversation_data: ConversationUpdate,
    db: Session = Depends(get_db),
):
    db_conversation = db.get(Conversation, conversation_id)

    if db_conversation is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Conversation with id {conversation_id} not found",
        )

    update_data = conversation_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(db_conversation, key, value)

    db.commit()
    db.refresh(db_conversation)

    return db_conversation


# DELETE CONVERSATION
@router.delete(
    "/{conversation_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    responses={404: {"model": APIErrorResponse}},    
)
def delete_conversation(
    conversation_id: int,
    db: Session = Depends(get_db),
):
    db_conversation = db.get(Conversation, conversation_id)

    if db_conversation is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Conversation with id {conversation_id} not found",
        )

    db.delete(db_conversation)
    db.commit()

    return None


# CREATE MESSAGE
@router.post(
    "/{conversation_id}/messages",
    response_model=MessageResponse,
    status_code=status.HTTP_201_CREATED,
    responses={404: {"model": APIErrorResponse}},
)
def create_message(
    conversation_id: int,
    message: MessageCreate,
    db: Session = Depends(get_db),
):
    # 1. Check whether the conversation exists
    db_conversation = db.get(Conversation, conversation_id)

    if db_conversation is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Conversation with id {conversation_id} not found",
        )

    # 2. Create message associated with this conversation
    # Very Important
    db_message = Message(
        conversation_id=conversation_id,
        **message.model_dump(),
    )

    # 3. Save message
    db.add(db_message)
    db.commit()
    db.refresh(db_message)

    return db_message


# GET ALL MESSAGES IN A CONVERSATION
@router.get(
    "/{conversation_id}/messages",
    response_model=list[MessageResponse],
)
def get_messages(
    conversation_id: int,
    db: Session = Depends(get_db),
):
    # 1. Check whether the conversation exists
    db_conversation = db.get(Conversation, conversation_id)

    if db_conversation is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Conversation with id {conversation_id} not found",
        )

    # 2. Retrieve messages belonging to this conversation
    stmt = (
        select(Message)
        .where(Message.conversation_id == conversation_id)
        .order_by(Message.created_at, Message.id)
    )

    messages = db.scalars(stmt).all()

    return messages