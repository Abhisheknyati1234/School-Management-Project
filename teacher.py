# app/schemas/teacher.py
from pydantic import BaseModel
from typing import Optional, List
from datetime import date
from Backend.app.schemas.user import UserDelete
from Backend.app.schemas.course import CourseDelete

class TeacherBase(BaseModel):
    employee_id: str
    hire_date: Optional[date]
    subjects: Optional[str]
    bio: Optional[str]

class TeacherCreate(TeacherBase):
    user_id: int

class TeacherUpdate(BaseModel):
    hire_date: Optional[date]
    subjects: Optional[str]
    bio: Optional[str]

class TeacherOut(TeacherBase):
    id: int
    user: UserDelete
    courses: Optional[List[CourseDelete]] = []

    class Config:
        orm_mode = True
