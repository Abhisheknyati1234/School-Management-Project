# app/utils/permissions.py
from functools import wraps
from fastapi import Depends, HTTPException, status
from Backend.app.api.deps import get_current_user
from Backend.app.models.user import RoleEnum, User

def role_required(allowed_roles: list[RoleEnum]):
    """
    Decorator to enforce role-based access control on route functions.
    Example:
        @router.post("/")
        @role_required([RoleEnum.admin, RoleEnum.teacher])
    """
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, current_user: User = Depends(get_current_user), **kwargs):
            if current_user.role not in allowed_roles:
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail="You don't have permission to perform this action"
                )
            return await func(*args, current_user=current_user, **kwargs)
        return wrapper
    return decorator
