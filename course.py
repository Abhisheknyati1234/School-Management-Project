# app/schemas/course.py
from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class CourseBase(BaseModel):
    code: str
    title: str
    description: Optional[str]
    credits: Optional[int] = 0

class CourseCreate(CourseBase):
    teacher_id: Optional[int]

class CourseUpdate(BaseModel):
    title: Optional[str]
    description: Optional[str]
    credits: Optional[int]
    teacher_id: Optional[int]

class CourseDelete(CourseBase):
    id: int
    teacher_id: Optional[int]
    created_at: datetime

    class Config:
        orm_mode = True
