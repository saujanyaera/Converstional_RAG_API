from services.booking_flow import process_booking_message
from services.intent_service import detect_intent
from services.memory_service import add_message
from services.state_manager import is_booking_in_progress
from rag.rag_service import answer_question
from core.types import ProcessMessageResponse


def _record_exchange(user_id: str, message: str, response: str) -> None:
    add_message(user_id, "user", message)
    add_message(user_id, "assistant", response)


def process_message(user_id: str, message: str) -> ProcessMessageResponse:
    if is_booking_in_progress(user_id):
        result = process_booking_message(user_id, message)
        _record_exchange(user_id, message, result["response"])
        return result

    intent = detect_intent(message)

    if intent["intent"] == "booking":
        result = process_booking_message(user_id, message)
        _record_exchange(user_id, message, result["response"])
        return result

    answer = answer_question(user_id, message)
    result: ProcessMessageResponse = {
        "completed": True,
        "response": answer,
    }
    _record_exchange(user_id, message, answer)
    return result
