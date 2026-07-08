from urllib.parse import quote

from app.core.services import entity_registry
from app.core.settings import settings
from app.providers.base_provider import BaseProvider


class DataverseProvider(BaseProvider):
    def __init__(self):
        if not settings.DATAVERSE_BASE_URL:
            raise ValueError("DATAVERSE_BASE_URL is required when PROVIDER=dataverse")

        self.base_url = settings.DATAVERSE_BASE_URL.rstrip("/")
        self.api_version = settings.DATAVERSE_API_VERSION.strip("/")
        self.timeout_seconds = settings.DATAVERSE_TIMEOUT_SECONDS

    def _get_entity_metadata(self, entity_name: str) -> dict:
        entity = entity_registry.get(entity_name)
        if not entity:
            raise ValueError(f"Unknown entity: {entity_name}")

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

    def get_all(self, entity_name: str):
        self.build_collection_url(entity_name)
        return []

    def get_by_id(self, entity_name: str, entity_id: str):
        self.build_detail_url(entity_name, entity_id)
        return None
