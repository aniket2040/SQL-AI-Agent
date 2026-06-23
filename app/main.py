from fastapi import FastAPI

from app.api.chat_router import (
    router as chat_router
)

app = FastAPI(
    title="SQL AI Agent",
    version="1.0.0"
)

app.include_router(
    chat_router
)