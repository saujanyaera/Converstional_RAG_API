from openai import OpenAI
from dotenv import load_dotenv
from core.config import get_settings
load_dotenv()
_client: OpenAI | None = None


def _get_client() -> OpenAI:
    global _client
    if _client is None:
        _client = OpenAI()
    return _client


def create_embedding(text: str) -> list[float]:
    settings = get_settings()
    response = _get_client().embeddings.create(
        model=settings.openai_embedding_model,
        input=text,
    )
    return response.data[0].embedding
