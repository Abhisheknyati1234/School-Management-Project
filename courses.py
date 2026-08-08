from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from Backend.app.models.course import Course
from Backend.app.schemas.course import CourseCreate, CourseDelete, CourseUpdate
from Backend.app.api.deps import get_db, require_role
from Backend.app.models.user import RoleEnum

router = APIRouter()


@router.post("/", response_model=CourseDelete)
def create_course(dto: CourseCreate, db: Session = Depends(get_db), _: str = Depends(require_role([RoleEnum.Admin, RoleEnum.Teacher]))):
    """Create a new course (Admin or Teacher only)."""
    course = Course(**dto.model_dump())
    db.add(course)
    db.commit()
    db.refresh(course)
    return course


@router.get("/", response_model=list[CourseDelete])
def list_courses(db: Session = Depends(get_db)):
    """List all courses."""
    return db.query(Course).all()


@router.get("/{course_id}", response_model=CourseDelete)
def get_course(course_id: int, db: Session = Depends(get_db)):
    """Get details of a specific course by ID."""
    course = db.query(Course).filter(Course.id == course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    return course


@router.put("/{course_id}", response_model=CourseUpdate)
def update_course(course_id: int, dto: CourseUpdate, db: Session = Depends(get_db), _: str = Depends(require_role([RoleEnum.Admin, RoleEnum.Teacher]))):
    """Update a course (Admin or Teacher only)."""
    course = db.query(Course).filter(Course.id == course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    for key, value in dto.model_dump(exclude_unset=True).items():
        setattr(course, key, value)
    db.commit()
    db.refresh(course)
    return course
