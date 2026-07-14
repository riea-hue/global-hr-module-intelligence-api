from typing import Any, Literal

from pydantic import BaseModel

from app.schemas.entities import QueryMetadataResponse

__all__ = ["QueryMetadataResponse", "StandardSuccessResponse"]


class StandardSuccessResponse(BaseModel):
    success: Literal[True] = True
    message: str
    data: Any | None = None
    metadata: dict[str, Any] | None = None
