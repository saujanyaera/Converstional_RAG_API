from typing import Literal, cast

import json

from core.config import get_settings
from core.redis_client import get_redis_client
from core.types import ChatMessage

CHAT_KEY_PREFIX = "chat:"


def _chat_key(user_id: str) -> str:
    return f"{CHAT_KEY_PREFIX}{user_id}"


def add_message(user_id: str, role: Literal["user", "assistant"], content: str) -> None:
    settings = get_settings()
    client = get_redis_client()
    key = _chat_key(user_id)
    message: ChatMessage = {"role": role, "content": content}
    client.rpush(key, json.dumps(message))
    client.expire(key, settings.chat_ttl_seconds)


def get_history(user_id: str, limit: int | None = None) -> list[ChatMessage]:
    settings = get_settings()
    client = get_redis_client()
    key = _chat_key(user_id)
    max_messages = limit if limit is not None else settings.chat_history_limit
    raw_messages = client.lrange(key, -max_messages, -1)
    return [cast(ChatMessage, json.loads(item)) for item in raw_messages]


def clear_history(user_id: str) -> None:
    client = get_redis_client()
    client.delete(_chat_key(user_id))
