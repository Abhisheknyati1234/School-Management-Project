# app/schemas/student.py
from pydantic import BaseModel
from typing import Optional, List
from datetime import date, datetime
from Backend.app.schemas.user import UserDelete
from Backend.app.schemas.course import CourseDelete

class StudentBase(BaseModel):
    admission_no: str
    date_of_birth: Optional[date]
    gender: Optional[str]
    address: Optional[str]
    guardian_name: Optional[str]
    guardian_contact: Optional[str]

class StudentCreate(StudentBase):
    user_id: int

class StudentUpdate(BaseModel):
    date_of_birth: Optional[date]
    gender: Optional[str]
    address: Optional[str]
    guardian_name: Optional[str]
    guardian_contact: Optional[str]

class StudentOut(StudentBase):
    id: int
    user: UserDelete
    courses: Optional[List[CourseDelete]] = []
    enrollment_date: datetime

    class Config:
        orm_mode = True
