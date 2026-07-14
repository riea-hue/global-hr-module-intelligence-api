from dataclasses import dataclass

from app.metadata.entity_registry import EntityRegistry
from app.metadata.metadata_loader import MetadataLoader
from app.providers.provider_factory import ProviderFactory
from app.repositories import EntityRepository
from app.security.authentication import AuthenticationService
from app.security.authorization import AuthorizationPolicy
from app.security.security_service import SecurityService
from app.services.entity_query_service import EntityQueryService


@dataclass(slots=True)
class ApplicationContainer:
    settings: object
    loader: MetadataLoader
    registry: EntityRegistry
    provider: object
    repository: EntityRepository
    query_service: EntityQueryService
    authentication: AuthenticationService
    authorization: AuthorizationPolicy

    @classmethod
    def build(cls, settings):
        loader = MetadataLoader(settings.METADATA_DIR)
        registry = EntityRegistry(loader)
        provider = ProviderFactory.get_provider(settings, registry)
        repository = EntityRepository(registry, provider)
        security_service = SecurityService(registry)
        return cls(
            settings=settings,
            loader=loader,
            registry=registry,
            provider=provider,
            repository=repository,
            query_service=EntityQueryService(repository),
            authentication=AuthenticationService(settings),
            authorization=AuthorizationPolicy(registry, security_service),
        )
