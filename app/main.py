from fastapi import FastAPI

from app.routers.chat_routers import chat_router

app = FastAPI()
app.include_router(chat_router)
