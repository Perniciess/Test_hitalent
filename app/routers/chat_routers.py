from fastapi import APIRouter, Depends, Query, Response, status
from sqlmodel import Session

from app.database.database import get_session
from app.schemas.chat_schemas import ChatCreate, ChatRead, ChatWithMessages
from app.schemas.message_schemas import MessageCreate, MessageRead
from app.services import chat_service, message_service

chat_router = APIRouter(prefix="/chats", tags=["chats"])


@chat_router.post("/", response_model=ChatRead)
def create_chat(payload: ChatCreate, session: Session = Depends(get_session)) -> ChatRead:
    chat = chat_service.create_chat(session, title=payload.title)
    return chat


@chat_router.post("/{id}/messages", response_model=MessageRead)
def send_message(id: int, payload: MessageCreate, session: Session = Depends(get_session)) -> MessageRead:
    msg = message_service.send_message(session, chat_id=id, text=payload.text)
    return msg


@chat_router.get("/{id}", response_model=ChatWithMessages)
def get_chat_by_id(
    id: int,
    limit: int = Query(default=20, ge=1, le=100),
    session: Session = Depends(get_session),
) -> ChatWithMessages:
    chat = chat_service.get_chat_with_messages(session, chat_id=id, limit=limit)
    return chat


@chat_router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_chat(id: int, session: Session = Depends(get_session)) -> Response:
    chat = chat_service.delete_chat(session, chat_id=id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
