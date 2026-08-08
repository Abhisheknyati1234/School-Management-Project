# app/services/grade_service.py
from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.models.grade import Grade
from app.schemas.grade import GradeCreate, GradeUpdate

class GradeService:
    @staticmethod
    def add_grade(dto: GradeCreate, db: Session):
        grade = Grade(**dto.model_dump())
        db.add(grade)
        db.commit()
        db.refresh(grade)
        return grade

    @staticmethod
    def get_grades_by_student(student_id: int, db: Session):
        return db.query(Grade).filter(Grade.student_id == student_id).all()

    @staticmethod
    def update_grade(grade_id: int, dto: GradeUpdate, db: Session):
        grade = db.query(Grade).filter(Grade.id == grade_id).first()
        if not grade:
            raise HTTPException(status_code=404, detail="Grade not found")
        for key, value in dto.model_dump(exclude_unset=True).items():
            setattr(grade, key, value)
        db.commit()
        db.refresh(grade)
        return grade
