# app/services/course_service.py
from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.models.course import Course
from app.schemas.course import CourseCreate, CourseUpdate

class CourseService:
    @staticmethod
    def create_course(dto: CourseCreate, db: Session):
        course = Course(**dto.model_dump())
        db.add(course)
        db.commit()
        db.refresh(course)
        return course

    @staticmethod
    def list_courses(db: Session):
        return db.query(Course).all()

    @staticmethod
    def get_course(course_id: int, db: Session):
        course = db.query(Course).filter(Course.id == course_id).first()
        if not course:
            raise HTTPException(status_code=404, detail="Course not found")
        return course

    @staticmethod
    def update_course(course_id: int, dto: CourseUpdate, db: Session):
        course = db.query(Course).filter(Course.id == course_id).first()
        if not course:
            raise HTTPException(status_code=404, detail="Course not found")
        for key, value in dto.model_dump(exclude_unset=True).items():
            setattr(course, key, value)
        db.commit()
        db.refresh(course)
        return course
