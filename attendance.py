# app/schemas/attendance.py
from pydantic import BaseModel
from typing import Optional
from datetime import date, datetime
from enum import Enum

class AttendanceStatus(str, Enum):
    present = "P"
    absent = "A"
    late = "L"
    excused = "E"

class AttendanceBase(BaseModel):
    student_id: int
    course_id: int
    date: date
    status: AttendanceStatus
    remark: Optional[str] = None

class AttendanceCreate(AttendanceBase):
    pass

class AttendanceUpdate(BaseModel):
    status: Optional[AttendanceStatus]
    remark: Optional[str]

class AttendanceOut(AttendanceBase):
    id: int
    recorded_at: datetime

    class Config:
        orm_mode = True
