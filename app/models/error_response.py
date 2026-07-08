from typing import Any, Literal

from pydantic import BaseModel


class ErrorResponse(BaseModel):
    success: Literal[False] = False
    error: str
    details: dict[str, Any] | None = None
