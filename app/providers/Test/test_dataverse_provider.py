import pytest

from app.core.settings import Settings
from app.metadata.entity_registry import EntityRegistry
from app.metadata.metadata_loader import MetadataLoader
from app.providers.contracts import ProviderConfigurationError
from app.providers.dataverse_provider import DataverseProvider


def _provider(base_url="https://example.crm.dynamics.com"):
    return DataverseProvider(
        Settings(DATAVERSE_BASE_URL=base_url),
        EntityRegistry(MetadataLoader()),
    )


def test_dataverse_provider_builds_collection_url():
    assert _provider().build_collection_url("workers") == (
        "https://example.crm.dynamics.com/api/data/v9.2/ghr_workers"
    )


def test_dataverse_provider_builds_detail_url():
    assert _provider().build_detail_url("workers", "W0001") == (
        "https://example.crm.dynamics.com/api/data/v9.2/ghr_workers"
        "(worker_id='W0001')"
    )


def test_missing_dataverse_base_url_raises_controlled_error():
    with pytest.raises(ProviderConfigurationError):
        DataverseProvider(Settings(DATAVERSE_BASE_URL=None), EntityRegistry(MetadataLoader()))
