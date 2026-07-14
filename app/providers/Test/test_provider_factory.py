import pytest

from app.core.settings import Settings
from app.metadata.entity_registry import EntityRegistry
from app.metadata.metadata_loader import MetadataLoader
from app.providers.contracts import ProviderConfigurationError
from app.providers.dataverse_provider import DataverseProvider
from app.providers.memory_provider import MemoryProvider
from app.providers.provider_factory import ProviderFactory


def _registry():
    return EntityRegistry(MetadataLoader())


def test_factory_returns_memory_provider():
    provider = ProviderFactory.get_provider(Settings(PROVIDER="memory"), _registry())
    assert isinstance(provider, MemoryProvider)


def test_factory_returns_dataverse_provider():
    settings = Settings(
        PROVIDER="dataverse",
        DATAVERSE_BASE_URL="https://example.crm.dynamics.com",
    )
    assert isinstance(ProviderFactory.get_provider(settings, _registry()), DataverseProvider)


def test_factory_raises_clean_error_for_invalid_provider():
    with pytest.raises(ProviderConfigurationError):
        ProviderFactory.get_provider(Settings(PROVIDER="invalid"), _registry())
