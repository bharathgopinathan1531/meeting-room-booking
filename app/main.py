from fastapi import FastAPI

from app.database.database import Base, engine
from app.database import models

from app.routes import employees, rooms, bookings, participants, auth

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Meeting Room Booking System"
)

app.include_router(employees.router)

app.include_router(rooms.router)

app.include_router(bookings.router)

app.include_router(participants.router)

app.include_router(auth.router)

@app.get("/")
def home():
    return{"message": "Meeting Room Booking System Running"}