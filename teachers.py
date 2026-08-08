from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from Backend.app.models.teacher import Teacher
from Backend.app.schemas.teacher import TeacherCreate, TeacherOut, TeacherUpdate
from Backend.app.api.deps import get_db, require_role
from Backend.app.models.user import RoleEnum

router = APIRouter()


@router.post("/", response_model=TeacherOut)
def create_teacher(dto: TeacherCreate, db: Session = Depends(get_db), _: str = Depends(require_role([RoleEnum.Admin]))):
    """Create a new teacher (Admin only)."""
    teacher = Teacher(**dto.model_dump())
    db.add(teacher)
    db.commit()
    db.refresh(teacher)
    return teacher


@router.get("/", response_model=list[TeacherOut])
def list_teachers(db: Session = Depends(get_db), _: str = Depends(require_role([RoleEnum.Admin, RoleEnum.Teacher]))):
    """List all teachers (Admin or Teacher)."""
    return db.query(Teacher).all()
