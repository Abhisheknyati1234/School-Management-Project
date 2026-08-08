# app/services/timetable_service.py
from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.models.timetable import Timetable
from app.schemas.timetable import TimetableCreate, TimetableUpdate

class TimetableService:
    @staticmethod
    def create_timetable(dto: TimetableCreate, db: Session):
        entry = Timetable(**dto.model_dump())
        db.add(entry)
        db.commit()
        db.refresh(entry)
        return entry

    @staticmethod
    def list_by_course(course_id: int, db: Session):
        return db.query(Timetable).filter(Timetable.course_id == course_id).all()

    @staticmethod
    def update_timetable(entry_id: int, dto: TimetableUpdate, db: Session):
        entry = db.query(Timetable).filter(Timetable.id == entry_id).first()
        if not entry:
            raise HTTPException(status_code=404, detail="Timetable entry not found")
        for key, value in dto.model_dump(exclude_unset=True).items():
            setattr(entry, key, value)
        db.commit()
        db.refresh(entry)
        return entry
