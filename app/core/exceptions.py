from uuid import uuid4

from fastapi import FastAPI, HTTPException
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.core.errors import ApplicationError


def _request_id(request) -> str:
    return getattr(request.state, "request_id", str(uuid4()))


def _response(request, status: int, code: str, message: str, details=None, retryable=False):
    return JSONResponse(
        status_code=status,
        content={
            "success": False,
            "error": {
                "code": code,
                "message": message,
                "details": details or [],
                "retryable": retryable,
            },
            "metadata": {"request_id": _request_id(request)},
        },
    )


def register_exception_handlers(app: FastAPI):
    @app.exception_handler(ApplicationError)
    async def application_exception_handler(request, exc: ApplicationError):
        return _response(
            request,
            exc.status_code,
            exc.code,
            exc.message,
            exc.details,
            exc.retryable,
        )

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(request, exc: RequestValidationError):
        details = [
            {"location": list(item["loc"]), "message": item["msg"]}
            for item in exc.errors()
        ]
        return _response(request, 400, "INVALID_REQUEST", "The request is invalid.", details)

    @app.exception_handler(HTTPException)
    async def http_exception_handler(request, exc: HTTPException):
        message = "Request failed."
        if isinstance(exc.detail, str):
            message = exc.detail
        elif isinstance(exc.detail, dict):
            message = str(exc.detail.get("message") or exc.detail.get("error") or message)
        return _response(request, exc.status_code, "HTTP_ERROR", message)

    @app.exception_handler(Exception)
    async def general_exception_handler(request, exc):
        return _response(
            request,
            500,
            "INTERNAL_ERROR",
            "An unexpected internal error occurred.",
        )
