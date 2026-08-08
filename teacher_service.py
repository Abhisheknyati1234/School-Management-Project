# app/services/teacher_service.py
from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.models.teacher import Teacher
from app.schemas.teacher import TeacherCreate, TeacherUpdate

class TeacherService:
    @staticmethod
    def create_teacher(dto: TeacherCreate, db: Session):
        teacher = Teacher(**dto.model_dump())
        db.add(teacher)
        db.commit()
        db.refresh(teacher)
        return teacher

    @staticmethod
    def list_teachers(db: Session):
        return db.query(Teacher).all()

    @staticmethod
    def get_teacher(teacher_id: int, db: Session):
        teacher = db.query(Teacher).filter(Teacher.id == teacher_id).first()
        if not teacher:
            raise HTTPException(status_code=404, detail="Teacher not found")
        return teacher

    @staticmethod
    def update_teacher(teacher_id: int, dto: TeacherUpdate, db: Session):
        teacher = db.query(Teacher).filter(Teacher.id == teacher_id).first()
        if not teacher:
            raise HTTPException(status_code=404, detail="Teacher not found")
        for key, value in dto.model_dump(exclude_unset=True).items():
            setattr(teacher, key, value)
        db.commit()
        db.refresh(teacher)
        return teacher
