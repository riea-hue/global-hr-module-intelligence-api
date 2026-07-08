from typing import Any, Literal

from pydantic import BaseModel


class StandardSuccessResponse(BaseModel):
    success: Literal[True] = True
    message: str
    data: Any | None = None
    metadata: dict[str, Any] | None = None


class QueryMetadataResponse(BaseModel):
    select: str | None = None
    filter: str | None = None
    orderby: str | None = None
    top: int | None = None
    skip: int | None = None
    count: bool = False
