from typing import Any, Literal

from pydantic import BaseModel

from app.models.api_response import QueryMetadataResponse


class EntityCollectionResponse(BaseModel):
    success: Literal[True] = True
    entity: str
    provider: str
    count: int
    total_count: int | None = None
    query: QueryMetadataResponse
    data: list[dict[str, Any]]
    metadata: dict[str, Any] | None = None
    message: str


class EntityDetailResponse(BaseModel):
    success: bool
    entity: str
    entity_id: str
    found: bool
    provider: str
    data: dict[str, Any] | None = None
    metadata: dict[str, Any] | None = None
    message: str
