# # app/api/auth.py

# from fastapi import APIRouter, Depends, HTTPException, status
# from sqlalchemy.orm import Session
# from fastapi.security import OAuth2PasswordRequestForm

# from app.database import get_db
# from app.models.user import User, RoleEnum
# from app.schemas.user import UserCreate, UserRead
# from app.utils.security import hash_password, verify_password, create_access_token

# router = APIRouter()


# @router.post("/register", response_model=UserRead)
# def register_user(user: UserCreate, db: Session = Depends(get_db)):
#     existing_user = db.query(User).filter(User.email == user.email).first()
#     if existing_user:
#         raise HTTPException(status_code=400, detail="Email already registered")

#     # ✅ Correct field: name instead of username
#     new_user = User(
#         name=user.name,
#         email=user.email,
#         password_hash=hash_password(user.password),
#         role=user.role
#     )

#     db.add(new_user)
#     db.commit()
#     db.refresh(new_user)
#     return new_user


# @router.post("/login")
# def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
#     user = db.query(User).filter(User.email == form_data.username).first()
#     if not user or not verify_password(form_data.password, user.password_hash):
#         raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

#     token = create_access_token({"sub": user.email, "role": user.role})
#     return {"access_token": token, "token_type": "bearer"}

# from fastapi import APIRouter, Depends, HTTPException, status
# from sqlalchemy.orm import Session
# from fastapi.security import OAuth2PasswordRequestForm

# from app.database import get_db
# from app.models.user import User, RoleEnum
# from app.schemas.user import UserCreate, UserRead
# from app.utils.security import hash_password, verify_password, create_access_token

# router = APIRouter()


# @router.post("/register", response_model=UserRead)
# def register_user(user: UserCreate, db: Session = Depends(get_db)):
#     # Check if email or username already exists
#     if db.query(User).filter(User.email == user.email).first():
#         raise HTTPException(status_code=400, detail="Email already registered")

#     if db.query(User).filter(User.username == user.username).first():
#         raise HTTPException(status_code=400, detail="Username already taken")

#     # Create new user
#     new_user = User(
#         username=user.username,
#         name=user.name,
#         email=user.email,
#         password_hash=hash_password(user.password),
#         role=user.role,
#     )

#     db.add(new_user)
#     db.commit()
#     db.refresh(new_user)
#     return new_user


# @router.post("/login")
# def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
#     """
#     OAuth2PasswordRequestForm requires `username` and `password` fields.
#     We'll use the username field here.
#     """
#     user = db.query(User).filter(User.username == form_data.username).first()
#     if not user or not verify_password(form_data.password, user.password_hash):
#         raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

#     token = create_access_token({"sub": user.username, "role": user.role})
#     return {"access_token": token, "token_type": "bearer"}

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm

from Backend.app.database import get_db
from Backend.app.models.user import User, RoleEnum
from Backend.app.schemas.user import UserCreate, UserRead
from Backend.app.utils.security import hash_password, verify_password, create_access_token

router = APIRouter()


@router.post("/register", response_model=UserRead)
def register_user(user: UserCreate, db: Session = Depends(get_db)):
    # Check if email or username already exists
    if db.query(User).filter(User.email == user.email).first():
        raise HTTPException(status_code=400, detail="Email already registered")

    if db.query(User).filter(User.username == user.username).first():
        raise HTTPException(status_code=400, detail="Username already taken")

    # Create new user
    new_user = User(
        username=user.username,
        name=user.name,
        email=user.email,
        password_hash=hash_password(user.password),
        role=user.role,
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


@router.post("/login")
def login(
    form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)
):
    """
    OAuth2PasswordRequestForm requires `username` and `password` fields.
    We'll use the username field here.
    """
    user = db.query(User).filter(User.username == form_data.username).first()
    if not user or not verify_password(form_data.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials"
        )

    token = create_access_token({"sub": user.username, "role": user.role})
    return {"access_token": token, "token_type": "bearer"}
