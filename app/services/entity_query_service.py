from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from app.core.errors import InvalidQueryError, RecordNotFoundError
from app.query import QueryEngine, QueryParams


@dataclass(frozen=True, slots=True)
class CollectionQuery:
    select: str | None = None
    filter: str | None = None
    orderby: str | None = None
    top: int | None = None
    skip: int | None = None
    include_total_count: bool = False


@dataclass(frozen=True, slots=True)
class CollectionServiceResult:
    entity: str
    provider: str
    rows: list[dict[str, Any]]
    count: int
    total_count: int | None
    metadata: dict[str, Any]
    query: CollectionQuery


@dataclass(frozen=True, slots=True)
class DetailServiceResult:
    entity: str
    entity_id: str
    provider: str
    row: dict[str, Any]
    metadata: dict[str, Any]


class EntityQueryService:
    def __init__(self, repository, query_engine: QueryEngine | None = None):
        self.repository = repository
        self.query_engine = query_engine or QueryEngine()

    @staticmethod
    def _validate(query: CollectionQuery) -> None:
        if query.top is not None and query.top < 0:
            raise InvalidQueryError("$top must be greater than or equal to zero.")
        if query.skip is not None and query.skip < 0:
            raise InvalidQueryError("$skip must be greater than or equal to zero.")

        from app.query.filter_engine import _parse_filter
        from app.query.orderby_engine import _parse_orderby

        if query.filter and _parse_filter(query.filter) is None:
            raise InvalidQueryError("The $filter expression is not supported.")
        if query.orderby and _parse_orderby(query.orderby) is None:
            raise InvalidQueryError("The $orderby expression is not supported.")

    def collection(
        self, entity_name: str, query: CollectionQuery
    ) -> CollectionServiceResult:
        self._validate(query)
        metadata = self.repository.describe(entity_name)
        rows = self.repository.list(entity_name)
        result = self.query_engine.execute(
            rows,
            QueryParams(
                select=query.select,
                filter=query.filter,
                orderby=query.orderby,
                top=query.top,
                skip=query.skip,
                count=query.include_total_count,
            ),
        )
        return CollectionServiceResult(
            entity=entity_name,
            provider=self.repository.provider_name,
            rows=result.rows,
            count=result.count,
            total_count=result.total_count if query.include_total_count else None,
            metadata=metadata,
            query=query,
        )

    def detail(self, entity_name: str, entity_id: str) -> DetailServiceResult:
        metadata = self.repository.describe(entity_name)
        row = self.repository.get(entity_name, entity_id)
        if row is None:
            raise RecordNotFoundError("The requested record was not found.")
        return DetailServiceResult(
            entity=entity_name,
            entity_id=entity_id,
            provider=self.repository.provider_name,
            row=row,
            metadata=metadata,
        )
