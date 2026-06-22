from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship

from app.database.database import Base


class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    email = Column(String, unique=True)
    department = Column(String)
    role = Column(String, default="Employee")
    password = Column(String)


class Room(Base):
    __tablename__ = "rooms"

    id = Column(Integer, primary_key=True, index=True)
    room_name = Column(String)
    capacity = Column(Integer)
    location = Column(String)
    is_available = Column(Boolean, default=True)


class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, index=True)

    employee_id = Column(Integer, ForeignKey("employees.id"))
    room_id = Column(Integer, ForeignKey("rooms.id"))

    meeting_title = Column(String)

    start_time = Column(DateTime)
    end_time = Column(DateTime)

    employee = relationship("Employee")
    room = relationship("Room")

class Participant(Base):
    __tablename__ = "participants"

    id = Column(Integer, primary_key=True, index=True)
    booking_id = Column(Integer)
    participant_name = Column(String)
    email = Column(String)