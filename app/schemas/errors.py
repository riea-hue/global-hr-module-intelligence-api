from typing import Any, Literal

from pydantic import BaseModel, Field


class ErrorBody(BaseModel):
    code: str
    message: str
    details: list[dict[str, Any]] = Field(default_factory=list)
    retryable: bool = False


class ErrorMetadata(BaseModel):
    request_id: str


class ErrorResponse(BaseModel):
    success: Literal[False] = False
    error: ErrorBody
    metadata: ErrorMetadata
