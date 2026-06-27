from fastapi import APIRouter
from sqlalchemy import text

from app.schemas import HealthResponse
from core.redis_client import get_redis_client
from rag.vector_store import chunk_count
from services.models import app_flask, db

router = APIRouter(tags=["health"])


@router.get("/health", response_model=HealthResponse)
def health_check() -> HealthResponse:
    redis_ok = False
    database_ok = False

    try:
        redis_ok = bool(get_redis_client().ping())
    except Exception:
        redis_ok = False

    try:
        with app_flask.app_context():
            db.session.execute(text("SELECT 1"))
        database_ok = True
    except Exception:
        database_ok = False

    all_ok = redis_ok and database_ok
    return HealthResponse(
        status="ok" if all_ok else "degraded",
        redis=redis_ok,
        database=database_ok,
        vector_chunks=chunk_count(),
    )
