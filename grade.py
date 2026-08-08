# app/schemas/grade.py
from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from enum import Enum

class GradeScale(str, Enum):
    A = "A"
    B = "B"
    C = "C"
    D = "D"
    F = "F"

class GradeBase(BaseModel):
    student_id: int
    course_id: int
    score: Optional[float]
    grade: Optional[GradeScale]
    term: Optional[str]
    remark: Optional[str]

class GradeCreate(GradeBase):
    pass

class GradeUpdate(BaseModel):
    score: Optional[float]
    grade: Optional[GradeScale]
    remark: Optional[str]

class GradeOut(GradeBase):
    id: int
    awarded_at: datetime

    class Config:
        orm_mode = True
