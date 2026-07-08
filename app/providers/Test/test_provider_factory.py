import pytest

from app.providers.dataverse_provider import DataverseProvider
from app.providers.memory_provider import MemoryProvider
from app.providers.provider_factory import ProviderFactory


def test_factory_returns_memory_provider_when_provider_is_memory(monkeypatch):
    monkeypatch.setattr("app.core.settings.settings.PROVIDER", "memory")

    provider = ProviderFactory.get_provider()

    assert isinstance(provider, MemoryProvider)


def test_factory_returns_dataverse_provider_when_provider_is_dataverse(monkeypatch):
    monkeypatch.setattr("app.core.settings.settings.PROVIDER", "dataverse")
    monkeypatch.setattr(
        "app.core.settings.settings.DATAVERSE_BASE_URL",
        "https://example.crm.dynamics.com",
    )

    provider = ProviderFactory.get_provider()

    assert isinstance(provider, DataverseProvider)


def test_factory_raises_clean_error_for_invalid_provider(monkeypatch):
    monkeypatch.setattr("app.core.settings.settings.PROVIDER", "invalid")

    with pytest.raises(ValueError, match="Unsupported provider"):
        ProviderFactory.get_provider()
