from fastapi import HTTPException
from sqlmodel import Session

from app.models.chat import Chat
from app.repository import chat_repository, message_repository
from app.schemas.chat_schemas import ChatRead, ChatWithMessages
from app.schemas.message_schemas import MessageRead


def create_chat(session: Session, *, title: str) -> ChatRead:
    title = title.strip()
    if not title:
        raise HTTPException(status_code=422, detail="Пустое название")
    chat = chat_repository.create_chat(session, title=title)
    return ChatRead.model_validate(chat)


def get_chat_with_messages(session: Session, *, chat_id: int, limit: int) -> ChatWithMessages:
    chat = chat_exists(session, chat_id=chat_id)

    messages = message_repository.get_messages(session, chat_id=chat_id, limit=limit)
    return ChatWithMessages(
        chat=ChatRead.model_validate(chat),
        messages=[MessageRead.model_validate(m) for m in messages],
    )


def delete_chat(session: Session, *, chat_id: int):
    chat = chat_exists(session, chat_id=chat_id)
    chat_repository.delete_chat(session, chat=chat)


def chat_exists(session: Session, *, chat_id: int) -> Chat:
    chat = chat_repository.get_chat_by_id(session, chat_id=chat_id)
    if chat is None:
        raise HTTPException(status_code=404, detail="Несуществующий чат")

    return chat
