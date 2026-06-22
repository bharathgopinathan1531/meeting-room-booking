from pydantic import BaseModel

class RoomCreate(BaseModel):
    room_name: str
    capacity: int
    location: str
    is_available: bool = True


class RoomResponse(BaseModel):
    id: int
    room_name: str
    capacity: int
    location: str
    is_available: bool

    class Config:
        from_attributes = True