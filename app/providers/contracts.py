from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
from typing import Any, Protocol, runtime_checkable


Record = dict[str, Any]


class ProviderCapability(StrEnum):
    COLLECTION = "collection"
    DETAIL = "detail"


@dataclass(frozen=True, slots=True)
class CollectionRequest:
    entity_name: str


@dataclass(frozen=True, slots=True)
class DetailRequest:
    entity_name: str
    entity_id: str
    primary_key: str


@dataclass(frozen=True, slots=True)
class CollectionResult:
    records: list[Record]


@dataclass(frozen=True, slots=True)
class DetailResult:
    record: Record | None


class ProviderError(Exception):
    """Safe, normalized base error raised by provider implementations."""


class ProviderConfigurationError(ProviderError):
    pass


class ProviderOperationError(ProviderError):
    pass


@runtime_checkable
class EntityProvider(Protocol):
    name: str
    capabilities: frozenset[ProviderCapability]

    def get_collection(self, request: CollectionRequest) -> CollectionResult: ...

    def get_detail(self, request: DetailRequest) -> DetailResult: ...
