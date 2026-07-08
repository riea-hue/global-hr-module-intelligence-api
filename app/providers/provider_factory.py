from app.core.settings import settings
from app.providers.dataverse_provider import DataverseProvider
from app.providers.memory_provider import MemoryProvider


class ProviderFactory:
    @staticmethod
    def get_provider():
        provider_name = settings.PROVIDER.lower()

        if provider_name == "memory":
            return MemoryProvider(dataset_source_path=settings.DATASET_SOURCE_PATH)

        if provider_name == "dataverse":
            return DataverseProvider()

        raise ValueError(f"Unsupported provider: {settings.PROVIDER}")
