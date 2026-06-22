from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.database.models import Participant
from app.schemas.participants import (
    ParticipantCreate,
    ParticipantResponse
)

router = APIRouter(
    prefix="/participants",
    tags=["Participants"]
)

@router.post("/", response_model=ParticipantResponse)
def create_participant(
    participant: ParticipantCreate,
    db: Session = Depends(get_db)
):
    new_participant = Participant(
        **participant.model_dump()
    )

    db.add(new_participant)
    db.commit()
    db.refresh(new_participant)

    return new_participant

@router.get("/", response_model=list[ParticipantResponse])
def get_participants(
    db: Session = Depends(get_db)
):
    return db.query(Participant).all()

@router.get("/{participant_id}",
            response_model=ParticipantResponse)
def get_participant(
    participant_id: int,
    db: Session = Depends(get_db)
):
    participant = db.query(
        Participant
    ).filter(
        Participant.id == participant_id
    ).first()

    if not participant:
        raise HTTPException(
            status_code=404,
            detail="Participant not found"
        )

    return participant

@router.delete("/{participant_id}")
def delete_participant(
    participant_id: int,
    db: Session = Depends(get_db)
):
    participant = db.query(
        Participant
    ).filter(
        Participant.id == participant_id
    ).first()

    if not participant:
        raise HTTPException(
            status_code=404,
            detail="Participant not found"
        )

    db.delete(participant)
    db.commit()

    return {
        "message": "Participant deleted successfully"
    }