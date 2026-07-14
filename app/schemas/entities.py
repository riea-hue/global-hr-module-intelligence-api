from typing import Any, Literal

from pydantic import BaseModel


class QueryMetadataResponse(BaseModel):
    select: str | None = None
    filter: str | None = None
    orderby: str | None = None
    top: int | None = None
    skip: int | None = None
    count: bool = False


class EntityCollectionResponse(BaseModel):
    success: Literal[True] = True
    entity: str
    provider: str
    count: int
    total_count: int | None = None
    query: QueryMetadataResponse
    data: list[dict[str, Any]]
    metadata: dict[str, Any] | None = None
    message: str = "Collection retrieved."


class EntityDetailResponse(BaseModel):
    success: Literal[True] = True
    entity: str
    entity_id: str
    found: Literal[True] = True
    provider: str
    data: dict[str, Any]
    metadata: dict[str, Any] | None = None
    message: str = "Record retrieved."
