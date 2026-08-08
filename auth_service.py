# app/services/auth_service.py
from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm
from app.models.user import User
from app.utils.security import hash_password, verify_password, create_access_token
from app.schemas.user import UserCreate
from app.models.user import RoleEnum

class AuthService:
    @staticmethod
    def register_user(dto: UserCreate, db: Session):
        existing = db.query(User).filter(User.email == dto.email).first()
        if existing:
            raise HTTPException(status_code=400, detail="Email already registered")
        user = User(
            username=dto.username,
            email=dto.email,
            hashed_password=hash_password(dto.password),
            role=dto.role
        )
        db.add(user)
        db.commit()
        db.refresh(user)
        return user

    @staticmethod
    def login(form_data: OAuth2PasswordRequestForm, db: Session):
        user = db.query(User).filter(User.username == form_data.username).first()
        if not user or not verify_password(form_data.password, user.hashed_password):
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
        token = create_access_token({"sub": user.username, "role": user.role(RoleEnum)})
        return {"access_token": token, "token_type": "bearer"}
