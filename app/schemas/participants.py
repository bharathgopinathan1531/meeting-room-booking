from pydantic import BaseModel

class ParticipantCreate(BaseModel):
    booking_id: int
    participant_name: str
    email: str

class ParticipantResponse(ParticipantCreate):
    id: int

    class Config:
        from_attributes = True