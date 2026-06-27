import json

from core.config import get_settings
from core.redis_client import get_redis_client
from core.types import BookingState

BOOKING_KEY_PREFIX = "booking:"

EMPTY_STATE: BookingState = {
    "name": None,
    "email": None,
    "date": None,
    "time": None,
}


def _booking_key(user_id: str) -> str:
    return f"{BOOKING_KEY_PREFIX}{user_id}"


def get_state(user_id: str) -> BookingState:
    client = get_redis_client()
    raw_state = client.get(_booking_key(user_id))
    if raw_state is None:
        return dict(EMPTY_STATE)
    return json.loads(raw_state)


def update_state(user_id: str, extracted_data: dict[str, str | None]) -> BookingState:
    settings = get_settings()
    client = get_redis_client()
    key = _booking_key(user_id)
    state = get_state(user_id)

    for field, value in extracted_data.items():
        if field in state and value is not None:
            state[field] = value  # type: ignore[literal-required]

    client.setex(key, settings.booking_state_ttl_seconds, json.dumps(state))
    return state


def clear_state(user_id: str) -> None:
    client = get_redis_client()
    client.delete(_booking_key(user_id))


def is_booking_in_progress(user_id: str) -> bool:
    state = get_state(user_id)
    return any(state[field] is not None for field in ("name", "email", "date", "time"))


def is_booking_complete(state: BookingState) -> bool:
    return all(state[field] is not None for field in ("name", "email", "date", "time"))
