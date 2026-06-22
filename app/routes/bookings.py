from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.database.models import Booking
from app.schemas.booking import BookingCreate, BookingResponse
from datetime import date
from app.services.email_service import send_booking_notification, send_meeting_remainder

router = APIRouter(
    prefix="/bookings",
    tags=["Bookings"]
)

@router.post("/", response_model=BookingResponse)
def create_booking(
    booking: BookingCreate,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db)
):

    if booking.end_time <= booking.start_time:
        raise HTTPException(
            status_code=400,
            detail="End time must be greater than start time"
        )

    existing_room_booking = db.query(Booking).filter(
        Booking.room_id == booking.room_id,
        Booking.start_time < booking.end_time,
        Booking.end_time > booking.start_time
    ).first()

    if existing_room_booking:
        raise HTTPException(
            status_code=400,
            detail="Room already booked for this time slot"
        )

    existing_employee_booking = db.query(Booking).filter(
        Booking.employee_id == booking.employee_id,
        Booking.start_time < booking.end_time,
        Booking.end_time > booking.start_time
    ).first()

    if existing_employee_booking:
        raise HTTPException(
            status_code=400,
            detail="Employee already has a meeting during this time"
        )

    new_booking = Booking(**booking.model_dump())

    db.add(new_booking)
    db.commit()
    db.refresh(new_booking)
    
    background_tasks.add_task(
        send_booking_notification,
        booking.meeting_title
    )
    
    background_tasks.add_task(
        send_meeting_remainder,
        booking.meeting_title
    )

    return new_booking

@router.get("/", response_model=list[BookingResponse])
def get_bookings(
    skip: int = 0,
    limit: int = 10,
    date: date = None,
    db: Session = Depends(get_db)
):
    query = db.query(Booking)
    
    if date:
        query = query.filter(
            Booking.start_time >= date,
            Booking.start_time < date.replace(day=date.day + 1)
            )
    
    return query.offset(skip).limit(limit).all()

@router.get("/{booking_id}",
            response_model=BookingResponse)
def get_booking(
    booking_id: int,
    db: Session = Depends(get_db)
):
    booking = db.query(Booking).filter(
        Booking.id == booking_id
    ).first()

    if not booking:
        raise HTTPException(
            status_code=404,
            detail="Booking not found"
        )

    return booking

@router.put("/{booking_id}", response_model=BookingResponse)
def update_booking(
    booking_id: int,
    employee_id: int,
    booking_data: BookingCreate,
    db: Session = Depends(get_db)
):

    booking = db.query(Booking).filter(
        Booking.id == booking_id
    ).first()

    if not booking:
        raise HTTPException(
            status_code=404,
            detail="Booking not found"
        )

    if booking.employee_id != employee_id:
        raise HTTPException(
            status_code=403,
            detail="You can update only your own booking"
        )

    booking.room_id = booking_data.room_id
    booking.meeting_title = booking_data.meeting_title
    booking.start_time = booking_data.start_time
    booking.end_time = booking_data.end_time

    db.commit()
    db.refresh(booking)

    return booking



@router.delete("/{booking_id}")
def delete_booking(
    booking_id: int,
    employee_id: int,
    db: Session = Depends(get_db)
):
    booking = db.query(Booking).filter(
        Booking.id == booking_id
    ).first()

    if not booking:
        raise HTTPException(
            status_code=404,
            detail="Booking not found"
        )
    if booking.employee_id != employee_id:
        raise HTTPException(
            status_code=403,
            detail="You can delete only your own booking"
        )

    db.delete(booking)
    db.commit()

    return {
        "message": "Booking deleted successfully"
    }