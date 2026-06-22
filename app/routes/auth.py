from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.database.models import Employee
from app.schemas.employee import EmployeeCreate

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/register")
def register(
    employee: EmployeeCreate,
    db: Session = Depends(get_db)
):
    new_employee = Employee(
        name=employee.name,
        email=employee.email,
        department=employee.department,
        role=employee.role,
        password=employee.password
    )

    db.add(new_employee)
    db.commit()
    db.refresh(new_employee)

    return {
        "message": "Employee registered successfully"
    }
    
@router.post("/login")
def login(
    email: str,
    password: str,
    db: Session = Depends(get_db)
):
    employee = db.query(Employee).filter(
        Employee.email == email
    ).first()

    if not employee:
        return {"message": "Invalid credentials"}

    if employee.password != password:
        return {"message": "Invalid credentials"}

    return {
        "message": "Login successful",
        "role": employee.role
    }