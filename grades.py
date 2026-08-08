from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from Backend.app.models.grade import Grade
from Backend.app.schemas.grade import GradeCreate, GradeUpdate, GradeOut
from Backend.app.api.deps import get_db, require_role
from Backend.app.models.user import RoleEnum

router = APIRouter()


@router.post("/", response_model=GradeOut)
def add_grade(
    dto: GradeCreate,
    db: Session = Depends(get_db),
    _: str = Depends(require_role([RoleEnum.Teacher, RoleEnum.Admin])),
):
    """Add a new grade (Teacher or Admin only)."""
    grade = Grade(**dto.model_dump())
    db.add(grade)
    db.commit()
    db.refresh(grade)
    return grade


@router.get("/student/{student_id}", response_model=list[GradeOut])
def get_student_grades(student_id: int, db: Session = Depends(get_db)):
    """Retrieve all grades for a student."""
    return db.query(Grade).filter(Grade.student_id == student_id).all()


@router.put("/{grade_id}", response_model=GradeUpdate)
def update_grade(
    grade_id: int,
    dto: GradeUpdate,
    db: Session = Depends(get_db),
    _: str = Depends(require_role([RoleEnum.Teacher, RoleEnum.Admin])),
):
    """Update a student's grade (Teacher or Admin only)."""
    grade = db.query(Grade).filter(Grade.id == grade_id).first()
    if not grade:
        raise HTTPException(status_code=404, detail="Grade not found")
    for key, value in dto.model_dump(exclude_unset=True).items():
        setattr(grade, key, value)
    db.commit()
    db.refresh(grade)
    return grade
