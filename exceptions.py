# app/utils/exceptions.py
from fastapi import HTTPException, Request
from fastapi.responses import JSONResponse
from fastapi import status

class AppException(Exception):
    """Custom exception class with message and status."""
    def __init__(self, message: str, status_code: int = status.HTTP_400_BAD_REQUEST):
        self.message = message
        self.status_code = status_code

async def app_exception_handler(request: Request, exc: AppException):
    """Handle AppException and return structured JSON."""
    return JSONResponse(
        status_code=exc.status_code,
        content={"error": exc.message, "path": request.url.path},
    )

async def http_exception_handler(request: Request, exc: HTTPException):
    """Custom HTTPException handler."""
    return JSONResponse(
        status_code=exc.status_code,
        content={"error": exc.detail, "path": request.url.path},
    )

def register_exception_handlers(app):
    """Register custom exception handlers with FastAPI app."""
    app.add_exception_handler(AppException, app_exception_handler)
    app.add_exception_handler(HTTPException, http_exception_handler)
