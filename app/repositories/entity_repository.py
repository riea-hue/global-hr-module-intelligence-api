from __future__ import annotations

from typing import Any

from app.core.errors import EntityNotFoundError, ProviderApplicationError
from app.providers.contracts import (
    CollectionRequest,
    DetailRequest,
    EntityProvider,
    ProviderError,
)


class EntityRepository:
    def __init__(self, registry, provider: EntityProvider):
        self.registry = registry
        self.provider = provider

    @property
    def provider_name(self) -> str:
        return self.provider.name

    def _require_entity(self, entity_name: str) -> dict[str, Any]:
        entity = self.registry.get(entity_name)
        if not entity:
            raise EntityNotFoundError("The requested entity was not found.")
        if not entity.get("primary_key_source_column"):
            raise EntityNotFoundError("The requested entity has no primary key.")
        return entity

    def describe(self, entity_name: str) -> dict[str, Any]:
        self._require_entity(entity_name)
        return self.registry.describe(entity_name)

    def list(self, entity_name: str) -> list[dict[str, Any]]:
        self._require_entity(entity_name)
        try:
            return self.provider.get_collection(
                CollectionRequest(entity_name)
            ).records
        except ProviderError as exc:
            raise ProviderApplicationError(
                "The data provider could not complete the request."
            ) from exc

    def get(self, entity_name: str, entity_id: str) -> dict[str, Any] | None:
        entity = self._require_entity(entity_name)
        try:
            return self.provider.get_detail(
                DetailRequest(
                    entity_name=entity_name,
                    entity_id=entity_id,
                    primary_key=entity["primary_key_source_column"],
                )
            ).record
        except ProviderError as exc:
            raise ProviderApplicationError(
                "The data provider could not complete the request."
            ) from exc
