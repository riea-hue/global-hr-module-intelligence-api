from urllib.parse import quote

from app.providers.base_provider import BaseProvider
from app.providers.contracts import (
    CollectionRequest,
    CollectionResult,
    DetailRequest,
    DetailResult,
    ProviderConfigurationError,
    ProviderOperationError,
)


class DataverseProvider(BaseProvider):
    name = "dataverse"

    def __init__(self, settings, registry, session=None):
        if not settings.DATAVERSE_BASE_URL:
            raise ProviderConfigurationError(
                "Dataverse is selected but its base URL is not configured."
            )
        self.registry = registry
        self.base_url = settings.DATAVERSE_BASE_URL.rstrip("/")
        self.api_version = settings.DATAVERSE_API_VERSION.strip("/")
        self.timeout_seconds = settings.DATAVERSE_TIMEOUT_SECONDS
        self.session = session

    def _get_entity_metadata(self, entity_name: str) -> dict:
        entity = self.registry.get(entity_name)
        if not entity:
            raise ProviderOperationError("The requested entity is not configured.")

        return entity

    def _get_entity_logical_name(self, entity_name: str) -> str:
        entity = self._get_entity_metadata(entity_name)
        return entity.get("dataverse_entity_logical_name") or entity_name

    def build_collection_url(self, entity_name: str) -> str:
        logical_name = quote(self._get_entity_logical_name(entity_name), safe="")
        return f"{self.base_url}/api/data/{self.api_version}/{logical_name}"

    def build_detail_url(self, entity_name: str, entity_id: str) -> str:
        entity = self._get_entity_metadata(entity_name)
        logical_name = quote(
            entity.get("dataverse_entity_logical_name") or entity_name,
            safe="",
        )
        primary_key = entity.get("primary_key_source_column")
        safe_entity_id = str(entity_id).replace("'", "''")

        return (
            f"{self.base_url}/api/data/{self.api_version}/{logical_name}"
            f"({primary_key}='{safe_entity_id}')"
        )

    def get_collection(self, request: CollectionRequest) -> CollectionResult:
        # Connection creation is deferred until an operation is requested.
        if self.session is None:
            return CollectionResult(records=[])
        try:
            response = self.session.get(
                self.build_collection_url(request.entity_name),
                timeout=self.timeout_seconds,
            )
            response.raise_for_status()
            return CollectionResult(records=response.json().get("value", []))
        except Exception as exc:
            raise ProviderOperationError("Dataverse collection request failed.") from exc

    def get_detail(self, request: DetailRequest) -> DetailResult:
        if self.session is None:
            return DetailResult(record=None)
        try:
            response = self.session.get(
                self.build_detail_url(request.entity_name, request.entity_id),
                timeout=self.timeout_seconds,
            )
            if response.status_code == 404:
                return DetailResult(record=None)
            response.raise_for_status()
            return DetailResult(record=response.json())
        except ProviderOperationError:
            raise
        except Exception as exc:
            raise ProviderOperationError("Dataverse detail request failed.") from exc
