from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    user_id: str = Field(..., min_length=1, description="Session identifier for Redis memory")
    message: str = Field(..., min_length=1, description="User message")


class ChatResponse(BaseModel):
    completed: bool
    response: str


class ChatMessageSchema(BaseModel):
    role: str
    content: str


class ChatHistoryResponse(BaseModel):
    user_id: str
    messages: list[ChatMessageSchema]


class IngestResponse(BaseModel):
    chunks_ingested: int
    filename: str


class BookingStateResponse(BaseModel):
    user_id: str
    name: str | None
    email: str | None
    date: str | None
    time: str | None
    in_progress: bool


class BookingRecord(BaseModel):
    id: int
    name: str
    email: str
    date: str
    time: str


class HealthResponse(BaseModel):
    status: str
    redis: bool
    database: bool
    vector_chunks: int
