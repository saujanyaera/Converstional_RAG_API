from fastapi import APIRouter, Depends

from app.dependencies import get_db_context
from app.schemas import ChatHistoryResponse, ChatMessageSchema, ChatRequest, ChatResponse
from services.memory_service import clear_history, get_history
from services.pipeline import process_message
from services.state_manager import clear_state, get_state, is_booking_in_progress

router = APIRouter(prefix="/chat", tags=["chat"])


@router.post("", response_model=ChatResponse)
def send_message(
    body: ChatRequest,
    _: None = Depends(get_db_context),
) -> ChatResponse:
    result = process_message(user_id=body.user_id, message=body.message)
    return ChatResponse(completed=result["completed"], response=result["response"])


@router.get("/history/{user_id}", response_model=ChatHistoryResponse)
def chat_history(user_id: str) -> ChatHistoryResponse:
    messages = get_history(user_id)
    return ChatHistoryResponse(
        user_id=user_id,
        messages=[ChatMessageSchema(**message) for message in messages],
    )


@router.delete("/history/{user_id}")
def delete_chat_history(user_id: str) -> dict[str, str]:
    clear_history(user_id)
    if is_booking_in_progress(user_id):
        clear_state(user_id)
    return {"message": f"Chat history and booking state cleared for {user_id}"}
