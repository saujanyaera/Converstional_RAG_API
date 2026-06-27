from datetime import datetime

from services.models import (
    app_flask,
    booking,
    db
)
from core.types import BookingServiceResult


def create_booking(
    name: str,
    email: str,
    booking_date: str,
    booking_time: str,
) -> BookingServiceResult:

    if not name.strip():
        return {"success": False, "message": "Name is required"}

    if not email.strip():
        return {"success": False, "message": "Email is required"}

    try:
        parsed_date = datetime.strptime(
            booking_date,
            "%Y-%m-%d"
        ).date()

        parsed_time = datetime.strptime(
            booking_time,
            "%H:%M"
        ).time()

    except ValueError:
        return {
            "success": False,
            "message": "Invalid date or time format. Use YYYY-MM-DD and HH:MM.",
        }

    with app_flask.app_context():

        existing_booking = booking.query.filter_by(
            date=parsed_date,
            time=parsed_time,
        ).first()

        if existing_booking:
            return {
                "success": False,
                "message": "Slot already booked"
            }

        new_booking = booking(
            name=name,
            email=email,
            date=parsed_date,
            time=parsed_time,
        )

        db.session.add(new_booking)
        db.session.commit()

        return {
            "success": True,
            "booking_id": new_booking.id,
            "message": (
                f"Interview booked successfully for {name} on "
                f"{booking_date} at {booking_time}."
            ),
        }


def list_bookings() -> list[dict[str, str | int]]:

    with app_flask.app_context():

        records = booking.query.order_by(
            booking.date.desc(),
            booking.time.desc()
        ).all()

        return [
            {
                "id": record.id,
                "name": record.name,
                "email": record.email,
                "date": record.date.isoformat(),
                "time": record.time.strftime("%H:%M"),
            }
            for record in records
        ]