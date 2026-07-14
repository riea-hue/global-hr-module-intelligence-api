from abc import ABC, abstractmethod

from app.providers.contracts import (
    CollectionRequest,
    CollectionResult,
    DetailRequest,
    DetailResult,
    ProviderCapability,
)


class BaseProvider(ABC):
    name = "base"
    capabilities = frozenset(
        {ProviderCapability.COLLECTION, ProviderCapability.DETAIL}
    )

    @abstractmethod
    def get_collection(self, request: CollectionRequest) -> CollectionResult:
        raise NotImplementedError

    @abstractmethod
    def get_detail(self, request: DetailRequest) -> DetailResult:
        raise NotImplementedError

    # Compatibility methods for existing internal consumers.
    def get_all(self, entity_name: str):
        return self.get_collection(CollectionRequest(entity_name)).records

    def get_by_id(
        self, entity_name: str, entity_id: str, primary_key: str = "id"
    ):
        return self.get_detail(
            DetailRequest(entity_name, entity_id, primary_key)
        ).record
