# app/schemas/timetable.py
from pydantic import BaseModel
from typing import Optional
from datetime import time, datetime
from enum import Enum

class DayOfWeek(str, Enum):
    monday = "monday"
    tuesday = "tuesday"
    wednesday = "wednesday"
    thursday = "thursday"
    friday = "friday"
    saturday = "saturday"

class TimetableBase(BaseModel):
    course_id: int
    teacher_id: Optional[int]
    day: DayOfWeek
    start_time: time
    end_time: time
    classroom: Optional[str]

class TimetableCreate(TimetableBase):
    pass

class TimetableUpdate(BaseModel):
    day: Optional[DayOfWeek]
    start_time: Optional[time]
    end_time: Optional[time]
    classroom: Optional[str]

class TimetableOut(TimetableBase):
    id: int
    created_at: datetime

    class Config:
        orm_mode = True
