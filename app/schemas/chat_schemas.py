from datetime import datetime

from sqlmodel import Field, SQLModel

from app.schemas.message_schemas import MessageRead


class ChatCreate(SQLModel):
    title: str = Field(min_length=1, max_length=200)


class ChatRead(SQLModel):
    id: int
    title: str
    created_at: datetime


class ChatWithMessages(SQLModel):
    chat: ChatRead
    messages: list[MessageRead] = []
