# Meeting Room Booking System

## Project Overview

The Meeting Room Booking System is a backend application built using FastAPI that allows organizations to manage meeting rooms, employees, participants, and room bookings efficiently.

The system provides secure APIs for room management, employee management, and booking operations with proper validation and database integration.

---

## Features

### Employee Management
- Create Employee
- View Employees
- Update Employee
- Delete Employee

### Room Management
- Create Meeting Room
- View Available Rooms
- Update Room Details
- Delete Room

### Participant Management
- Add Participants
- View Participants
- Manage Participant Information

### Booking Management
- Create Booking
- View Bookings
- Update Booking
- Cancel Booking

### Additional Features
- SQLAlchemy ORM Integration
- SQLite Database
- Pydantic Validation
- Alembic Database Migration
- Docker Support
- Pytest Unit Testing
- Swagger API Documentation

---

## Tech Stack

| Technology | Purpose |
|------------|----------|
| Python 3.13 | Programming Language |
| FastAPI | Backend Framework |
| SQLAlchemy | ORM |
| SQLite | Database |
| Pydantic | Data Validation |
| Alembic | Database Migration |
| Pytest | Testing |
| Docker | Containerization |
| Uvicorn | ASGI Server |

---

## Project Structure

```text
meeting-room-booking/
│
├── alembic/
│   ├── versions/
│   ├── env.py
│   └── script.py.mako
│
├── app/
│   ├── database/
│   │   ├── database.py
│   │   └── models.py
│   │
│   ├── routes/
│   │   ├── employees.py
│   │   ├── rooms.py
│   │   ├── bookings.py
│   │   └── participants.py
│   │
│   ├── schemas/
│   │   ├── employee.py
│   │   ├── room.py
│   │   ├── booking.py
│   │   └── participants.py
│   │
│   ├── services/
│   │   ├── booking_service.py
│   │   └── email_service.py
│   │
│   ├── utils/
│   │   ├── auth.py
│   │   └── dependencies.py
│   │
│   └── main.py
│
├── tests/
│   ├── test_booking.py
│   ├── test_employee.py
│   └── test_room.py
│
├── Dockerfile
├── requirements.txt
├── schema.sql
├── alembic.ini
├── README.md
└── meeting_room.db