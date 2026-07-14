import inspect

import pytest

from app.core.errors import InvalidQueryError, RecordNotFoundError
from app.core.settings import Settings
from app.metadata.entity_registry import EntityRegistry
from app.metadata.metadata_loader import MetadataLoader
from app.providers.contracts import EntityProvider
from app.providers.provider_factory import ProviderFactory
from app.repositories import EntityRepository
from app.services.entity_query_service import CollectionQuery, EntityQueryService


@pytest.fixture
def stack():
    registry = EntityRegistry(MetadataLoader())
    provider = ProviderFactory.get_provider(Settings(PROVIDER="memory"), registry)
    repository = EntityRepository(registry, provider)
    return registry, provider, repository, EntityQueryService(repository)


def test_provider_implements_runtime_contract(stack):
    assert isinstance(stack[1], EntityProvider)


def test_repository_resolves_primary_keys_for_every_entity(stack):
    registry, _, repository, _ = stack
    for entity_name in registry.list_entities():
        assert registry.get_primary_key(entity_name)
        assert isinstance(repository.list(entity_name), list)


def test_service_count_contract_and_query_order(stack):
    service = stack[3]
    without_count = service.collection("absence_plans", CollectionQuery(top=1))
    with_count = service.collection(
        "absence_plans", CollectionQuery(top=1, include_total_count=True)
    )
    assert without_count.count == 1
    assert without_count.total_count is None
    assert with_count.count == 1
    assert with_count.total_count == 3


def test_service_rejects_malformed_filter(stack):
    with pytest.raises(InvalidQueryError):
        stack[3].collection(
            "workers", CollectionQuery(filter="worker_status contains 'Active'")
        )


def test_service_raises_missing_record(stack):
    with pytest.raises(RecordNotFoundError):
        stack[3].detail("workers", "DOES_NOT_EXIST")


def test_service_module_is_framework_neutral():
    import app.services.entity_query_service as module

    assert "fastapi" not in inspect.getsource(module).casefold()
