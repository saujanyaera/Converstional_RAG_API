from services.booking_service import create_booking
from services.llm_service import extract_booking_details
from services.state_manager import (
    clear_state,
    get_state,
    is_booking_complete,
    update_state,
)
from core.types import BookingState, ProcessMessageResponse

QUESTIONS:dict[str, str]={
    "name":"What is your name?",
    "email":"What is your email?",
    "date":"What date would you like to schedule the interview? (YYYY-MM-DD)",
    "time":"What time would you like to schedule the interview? (HH:MM, 24-hour)",
}


def get_missing_field(state: BookingState) -> str | None:
    for field in ("name", "email", "date", "time"):
        if state[field] is None:
            return field
    return None


def process_booking_message(user_id: str, message: str) -> ProcessMessageResponse:
    current_state = get_state(user_id)
    extracted_data = extract_booking_details(message, current_state)
    state = update_state(user_id, extracted_data)
    missing_field = get_missing_field(state)

    if missing_field:
        return {
            "completed": False,
            "response": QUESTIONS[missing_field],
        }

    if not is_booking_complete(state):
        return {
            "completed": False,
            "response": "Some booking details are still missing. Please try again.",
        }

    result = create_booking(
        name=state["name"] or "",
        email=state["email"] or "",
        booking_date=state["date"] or "",
        booking_time=state["time"] or "",
    )

    clear_state(user_id)

    return {
        "completed": result["success"],
        "response": result["message"],
    }
