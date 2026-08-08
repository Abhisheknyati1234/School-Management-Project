# app/services/attendance_service.py
from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.models.attendance import Attendance
from app.schemas.attendance import AttendanceCreate, AttendanceUpdate

class AttendanceService:
    @staticmethod
    def record_attendance(dto: AttendanceCreate, db: Session):
        record = Attendance(**dto.model_dump())
        db.add(record)
        db.commit()
        db.refresh(record)
        return record

    @staticmethod
    def get_attendance_by_course(course_id: int, db: Session):
        return db.query(Attendance).filter(Attendance.course_id == course_id).all()

    @staticmethod
    def update_attendance(record_id: int, dto: AttendanceUpdate, db: Session):
        record = db.query(Attendance).filter(Attendance.id == record_id).first()
        if not record:
            raise HTTPException(status_code=404, detail="Attendance record not found")
        for key, value in dto.model_dump(exclude_unset=True).items():
            setattr(record, key, value)
        db.commit()
        db.refresh(record)
        return record
