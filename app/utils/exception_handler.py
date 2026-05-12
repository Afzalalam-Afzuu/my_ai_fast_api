from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from app.utils.response_handler import handle_response
# Unexpected errors
async def global_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content=handle_response(
            success=False,
            data=None,
            message="Internal Server Error",
            error_message=str(exc)
        )
    )

# HTTPException
async def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content=handle_response(
            success=False,
            data=None,
            message=exc.error_message,
            error_message=None
        )
    )

# Validation errors
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=422,
        content=handle_response(
            success=False,
            data=None,
            message="Validation Error",
            error_message=exc.errors()
        )
    )
