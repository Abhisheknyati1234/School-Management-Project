# # app/services/user_service.py
# from fastapi import HTTPException
# from sqlalchemy.orm import Session
# from app.models.user import User

# class UserService:
#     @staticmethod
#     def list_users(db: Session):
#         return db.query(User).all()

#     @staticmethod
#     def get_user(user_id: int, db: Session):
#         user = db.query(User).filter(User.id == user_id).first()
#         if not user:
#             raise HTTPException(status_code=404, detail="User not found")
#         return user

from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.models.user import User


class UserService:
    @staticmethod
    def list_users(db: Session):
        return db.query(User).all()

    @staticmethod
    def get_user(user_id: int, db: Session):
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        return user

    @staticmethod
    def get_user_by_username(username: str, db: Session):
        user = db.query(User).filter(User.username == username).first()
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        return user
