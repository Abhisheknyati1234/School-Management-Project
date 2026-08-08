# app/services/student_service.py
from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.models.student import Student
from app.schemas.student import StudentCreate, StudentUpdate

class StudentService:
    @staticmethod
    def create_student(dto: StudentCreate, db: Session):
        student = Student(**dto.model_dump())
        db.add(student)
        db.commit()
        db.refresh(student)
        return student

    @staticmethod
    def list_students(db: Session):
        return db.query(Student).all()

    @staticmethod
    def get_student(student_id: int, db: Session):
        student = db.query(Student).filter(Student.id == student_id).first()
        if not student:
            raise HTTPException(status_code=404, detail="Student not found")
        return student

    @staticmethod
    def update_student(student_id: int, dto: StudentUpdate, db: Session):
        student = db.query(Student).filter(Student.id == student_id).first()
        if not student:
            raise HTTPException(status_code=404, detail="Student not found")
        for key, value in dto.model_dump(exclude_unset=True).items():
            setattr(student, key, value)
        db.commit()
        db.refresh(student)
        return student

    @staticmethod
    def delete_student(student_id: int, db: Session):
        student = db.query(Student).filter(Student.id == student_id).first()
        if not student:
            raise HTTPException(status_code=404, detail="Student not found")
        db.delete(student)
        db.commit()
        return {"message": "Student deleted successfully"}
