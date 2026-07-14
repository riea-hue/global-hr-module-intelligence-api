from app.providers.dataverse_provider import DataverseProvider
from app.providers.memory_provider import MemoryProvider
from app.providers.contracts import ProviderConfigurationError


class ProviderFactory:
    @staticmethod
    def get_provider(settings, registry, *, dataverse_session=None):
        provider_name = settings.PROVIDER.lower()

        if provider_name == "memory":
            return MemoryProvider(dataset_source_path=settings.DATASET_SOURCE_PATH)

        if provider_name == "dataverse":
            return DataverseProvider(settings, registry, dataverse_session)

        raise ProviderConfigurationError("The configured provider is unsupported.")
