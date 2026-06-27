from fastapi import APIRouter, Depends

from app.dependencies import get_db_context
from app.schemas import BookingRecord, BookingStateResponse
from services.booking_service import list_bookings
from services.state_manager import get_state, is_booking_in_progress

router = APIRouter(prefix="/bookings", tags=["bookings"])


@router.get("", response_model=list[BookingRecord])
def get_bookings(_: None = Depends(get_db_context)) -> list[BookingRecord]:
    records = list_bookings()
    return [BookingRecord(**record) for record in records]


@router.get("/state/{user_id}", response_model=BookingStateResponse)
def get_booking_state(user_id: str) -> BookingStateResponse:
    state = get_state(user_id)
    return BookingStateResponse(
        user_id=user_id,
        name=state["name"],
        email=state["email"],
        date=state["date"],
        time=state["time"],
        in_progress=is_booking_in_progress(user_id),
    )
