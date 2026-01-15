from sqlmodel import Session

from app.models.chat import Chat


def get_chat_by_id(session: Session, *, chat_id: int) -> Chat | None:
    chat = session.get(Chat, chat_id)
    if chat is None:
        return None
    return chat


def create_chat(session: Session, *, title: str) -> Chat:
    chat = Chat(title=title)
    session.add(chat)
    session.commit()
    session.refresh(chat)
    return chat


def delete_chat(session: Session, *, chat: Chat) -> None:
    session.delete(chat)
    session.commit()
