from app.providers.memory_provider import MemoryProvider
from app.providers.provider_factory import ProviderFactory
from app.providers.base_provider import BaseProvider


from app.providers.base_provider import BaseProvider
from app.providers.memory_provider import MemoryProvider


DATASET_SOURCE_PATH = "data/global_hr_dataset_source_v1.json"


def test_memory_provider_is_base_provider():
    provider = MemoryProvider(dataset_source_path=DATASET_SOURCE_PATH)

    assert isinstance(provider, BaseProvider)


def test_memory_provider_get_all_workers():
    provider = MemoryProvider(dataset_source_path=DATASET_SOURCE_PATH)

    workers = provider.get_all("workers")

    assert isinstance(workers, list)
    assert len(workers) > 0


def test_memory_provider_get_unknown_entity_returns_empty_list():
    provider = MemoryProvider(dataset_source_path=DATASET_SOURCE_PATH)

    rows = provider.get_all("unknown_entity")

    assert rows == []


def test_memory_provider_get_worker_by_id():
    provider = MemoryProvider(dataset_source_path=DATASET_SOURCE_PATH)

    workers = provider.get_all("workers")
    worker_id = workers[0]["worker_id"]

    worker = provider.get_by_id("workers", worker_id)

    assert worker is not None
    assert worker["worker_id"] == worker_id


def test_memory_provider_get_unknown_worker_returns_none():
    provider = MemoryProvider(dataset_source_path=DATASET_SOURCE_PATH)

    worker = provider.get_by_id("workers", "UNKNOWN_WORKER_ID")

    assert worker is None