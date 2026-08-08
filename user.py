# from pydantic import BaseModel, EmailStr
# from typing import Optional
# from app.models.user import RoleEnum


# # Base model shared by multiple schemas
# class UserBase(BaseModel):
#     name: str
#     email: EmailStr
#     role: RoleEnum


# # For creating new users
# class UserCreate(UserBase):
#     password: str


# # For updating existing users
# class UserUpdate(BaseModel):
#     name: Optional[str] = None
#     email: Optional[EmailStr] = None
#     password: Optional[str] = None
#     role: Optional[RoleEnum] = None


# # For reading user data (responses)
# class UserRead(UserBase):
#     id: int

#     class Config:
#         orm_mode = True


# # For deleting a user
# class UserDelete(BaseModel):
#     id: int
#     role: str

from pydantic import BaseModel, EmailStr
from typing import Optional
from Backend.app.models.user import RoleEnum


# Shared base schema
class UserBase(BaseModel):
    username: str
    name: str
    email: EmailStr
    role: RoleEnum


# For creating new users
class UserCreate(UserBase):
    password: str


# For updating existing users
class UserUpdate(BaseModel):
    username: Optional[str] = None
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    password: Optional[str] = None
    role: Optional[RoleEnum] = None


# For reading user data
class UserRead(UserBase):
    id: int

    class Config:
        from_attributes = True  # replaces orm_mode in Pydantic v2


# For deleting a user
class UserDelete(BaseModel):
    id: int
    role: str
