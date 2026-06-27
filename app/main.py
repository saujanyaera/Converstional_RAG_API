from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.routers import bookings, chat, health, ingest
from core.config import get_settings
from core.redis_client import get_redis_client
from services.models import init_db


@asynccontextmanager
async def lifespan(_: FastAPI):
    get_settings()
    init_db()
    get_redis_client().ping()
    yield


app = FastAPI(
    title="Custom RAG Assistant API",
    description=(
        "Custom RAG with Redis chat memory, multi-turn conversations, "
        "and LLM-driven interview booking."
    ),
    version="1.0.0",
    lifespan=lifespan,
)

app.include_router(health.router)
app.include_router(chat.router)
app.include_router(ingest.router)
app.include_router(bookings.router)
