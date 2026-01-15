from sqlalchemy import desc
from sqlmodel import Session, select

from app.models.message import Message


def send_message(session: Session, *, chat_id: int, text: str) -> Message:
    message = Message(chat_id=chat_id, text=text)
    session.add(message)
    session.commit()
    session.refresh(message)
    return message


def get_messages(session: Session, *, chat_id: int, limit: int) -> list[Message]:
    messages = list(
        session.exec(select(Message).where(Message.chat_id == chat_id).order_by(desc("created_at")).limit(limit)).all()
    )
    return messages
