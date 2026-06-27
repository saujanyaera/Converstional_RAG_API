from typing import Literal, TypedDict


class BookingState(TypedDict):
    name: str | None
    email: str | None
    date: str | None
    time: str | None


class IntentResult(TypedDict):
    intent: Literal["booking", "rag"]


class BookingExtraction(TypedDict):
    name: str | None
    email: str | None
    date: str | None
    time: str | None


class ProcessMessageResponse(TypedDict):
    completed: bool
    response: str


class BookingServiceResult(TypedDict, total=False):
    success: bool
    message: str
    booking_id: int


class ChatMessage(TypedDict):
    role: Literal["user", "assistant", "system"]
    content: str
