from dataclasses import dataclass
from typing import Any


@dataclass(slots=True)
class QueryParams:
    select: str | None = None
    filter: str | None = None
    orderby: str | None = None
    top: int | None = None
    skip: int | None = None
    count: bool = False


@dataclass(slots=True)
class QueryResult:
    rows: list[dict[str, Any]]
    count: int
    total_count: int
    query: QueryParams
