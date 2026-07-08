from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse


def _normalize_error_detail(detail) -> tuple[str, dict]:
    if isinstance(detail, dict):
        error = detail.get("error") or detail.get("message") or "Request failed."
        details = detail.get("details") or {
            key: value
            for key, value in detail.items()
            if key not in {"error", "message"}
        }
        return str(error), details

    return str(detail), {}


def register_exception_handlers(app: FastAPI):

    @app.exception_handler(HTTPException)
    async def http_exception_handler(request, exc: HTTPException):
        error, details = _normalize_error_detail(exc.detail)

        return JSONResponse(
            status_code=exc.status_code,
            content={
                "success": False,
                "error": error,
                "details": details,
            },
        )

    @app.exception_handler(Exception)
    async def general_exception_handler(request, exc):

        return JSONResponse(
            status_code=500,
            content={
                "success": False,
                "error": str(exc),
                "details": {},
            },
        )
