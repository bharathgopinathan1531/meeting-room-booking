from pydantic import BaseModel, EmailStr


class EmployeeCreate(BaseModel):
    name: str
    email: EmailStr
    department: str
    role: str
    password: str

class EmployeeResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    department: str
    role: str

    class Config:
        from_attributes = True