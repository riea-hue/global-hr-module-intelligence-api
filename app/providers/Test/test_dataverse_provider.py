import pytest

from app.providers.dataverse_provider import DataverseProvider


def test_dataverse_provider_builds_collection_url(monkeypatch):
    monkeypatch.setattr(
        "app.core.settings.settings.DATAVERSE_BASE_URL",
        "https://example.crm.dynamics.com",
    )
    monkeypatch.setattr("app.core.settings.settings.DATAVERSE_API_VERSION", "v9.2")

    provider = DataverseProvider()

    assert (
        provider.build_collection_url("workers")
        == "https://example.crm.dynamics.com/api/data/v9.2/ghr_workers"
    )


def test_dataverse_provider_builds_detail_url(monkeypatch):
    monkeypatch.setattr(
        "app.core.settings.settings.DATAVERSE_BASE_URL",
        "https://example.crm.dynamics.com/",
    )
    monkeypatch.setattr("app.core.settings.settings.DATAVERSE_API_VERSION", "v9.2")

    provider = DataverseProvider()

    assert (
        provider.build_detail_url("workers", "W0001")
        == "https://example.crm.dynamics.com/api/data/v9.2/ghr_workers(worker_id='W0001')"
    )


def test_missing_dataverse_base_url_raises_controlled_error(monkeypatch):
    monkeypatch.setattr("app.core.settings.settings.DATAVERSE_BASE_URL", None)

    with pytest.raises(ValueError, match="DATAVERSE_BASE_URL is required"):
        DataverseProvider()
