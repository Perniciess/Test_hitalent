from datetime import datetime

from sqlmodel import Field, SQLModel


class MessageCreate(SQLModel):
    text: str = Field(min_length=1, max_length=5000)


class MessageRead(SQLModel):
    id: int
    chat_id: int
    text: str
    created_at: datetime
