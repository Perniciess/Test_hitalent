from fastapi import HTTPException
from sqlmodel import Session

from app.repository import message_repository
from app.schemas.message_schemas import MessageRead
from app.services.chat_service import chat_exists


def send_message(session: Session, *, chat_id: int, text: str) -> MessageRead:
    text = text.strip()
    if not text:
        raise HTTPException(status_code=422, detail="Пустое сообщение")
    chat_exists(session, chat_id=chat_id)
    msg = message_repository.send_message(session, chat_id=chat_id, text=text)
    return MessageRead.model_validate(msg)
