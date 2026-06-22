from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.database.models import Room
from app.schemas.room import RoomCreate, RoomResponse
from app.utils.dependencies import admin_only

router = APIRouter(
    prefix="/rooms",
    tags=["Rooms"]
)

@router.post("/", response_model=RoomResponse)
def create_room(
    room: RoomCreate,
    role: str,
    db: Session = Depends(get_db)
):
    admin_only("Admin")
    
    new_room = Room(**room.model_dump())

    db.add(new_room)
    db.commit()
    db.refresh(new_room)

    return new_room

@router.get("/", response_model=list[RoomResponse])
def get_rooms(
    capacity: int = None,
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db)
):
    query = db.query(Room)
    
    if capacity:
        query = query.filter(
            Room.capacity >= capacity
        )
    return query.offset(skip).limit(limit).all()

@router.get("/{room_id}",
            response_model=RoomResponse)
def get_room(
    room_id: int,
    db: Session = Depends(get_db)
):
    room = db.query(Room).filter(
        Room.id == room_id
    ).first()

    if not room:
        raise HTTPException(
            status_code=404,
            detail="Room not found"
        )

    return room

@router.put("/{room_id}",
            response_model=RoomResponse)
def update_room(
    room_id: int,
    room_data: RoomCreate,
    role: str,
    db: Session = Depends(get_db)
):
    admin_only("Admin")
    
    room = db.query(Room).filter(
        Room.id == room_id
    ).first()

    if not room:
        raise HTTPException(
            status_code=404,
            detail="Room not found"
        )

    room.room_name = room_data.room_name
    room.capacity = room_data.capacity
    room.location = room_data.location
    room.is_available = room_data.is_available

    db.commit()
    db.refresh(room)

    return room

@router.delete("/{room_id}")
def delete_room(
    room_id: int,
    role: str,
    db: Session = Depends(get_db)
):

    admin_only("Admin")

    room = db.query(Room).filter(
        Room.id == room_id
    ).first()

    if not room:
        raise HTTPException(
            status_code=404,
            detail="Room not found"
        )

    db.delete(room)
    db.commit()

    return {
        "message": "Room deleted successfully"
    }