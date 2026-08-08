from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from Backend.app.models.student import Student
from Backend.app.schemas.student import StudentCreate, StudentOut, StudentUpdate
from Backend.app.api.deps import get_db, require_role
from Backend.app.models.user import RoleEnum

router = APIRouter()

@router.post("/", response_model=StudentOut)
def create_student(dto: StudentCreate, db: Session = Depends(get_db), _: str = Depends(require_role([RoleEnum.Admin]))):
    student = Student(**dto.model_dump())
    db.add(student)
    db.commit()
    db.refresh(student)
    return student


@router.get("/", response_model=list[StudentOut])
def list_students(db: Session = Depends(get_db), _: str = Depends(require_role([RoleEnum.Admin, RoleEnum.Teacher]))):
    return db.query(Student).all()


@router.get("/{student_id}", response_model=StudentOut)
def get_student(student_id: int, db: Session = Depends(get_db), _: str = Depends(require_role([RoleEnum.Admin, RoleEnum.Teacher, RoleEnum.Student]))):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student


@router.put("/{student_id}", response_model=StudentOut)
def update_student(student_id: int, dto: StudentUpdate, db: Session = Depends(get_db), _: str = Depends(require_role([RoleEnum.Admin]))):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    for key, value in dto.model_dump(exclude_unset=True).items():
        setattr(student, key, value)
    db.commit()
    db.refresh(student)
    return student


@router.delete("/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db), _: str = Depends(require_role([RoleEnum.Admin]))):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    db.delete(student)
    db.commit()
    return {"message": "Student deleted successfully"}
