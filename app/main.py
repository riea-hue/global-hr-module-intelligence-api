from fastapi import FastAPI
from fastapi.openapi.utils import get_openapi

from app.api.routers.ai import router as ai_router
from app.api.routers.system import router as system_router
from app.core.container import ApplicationContainer
from app.core.exceptions import register_exception_handlers
from app.core.middleware import request_logger
from app.core.settings import Settings
from app.generators.router_generator import build_entity_router
from app.routers.metadata import router as metadata_router


def create_app(
    settings: Settings | None = None,
    *,
    dependency_overrides: dict | None = None,
) -> FastAPI:
    application_settings = settings or Settings()
    container = ApplicationContainer.build(application_settings)
    application = FastAPI(
        title=application_settings.APP_NAME,
        version=application_settings.VERSION,
        description=(
            "Metadata-driven Enterprise HR API powered by Global HR JSON contracts."
        ),
    )
    application.state.container = container
    application.middleware("http")(request_logger)
    register_exception_handlers(application)

    application.include_router(system_router)
    application.include_router(metadata_router)
    application.include_router(ai_router)
    application.include_router(build_entity_router(container.registry))
    # Compatibility surface retained but hidden from the canonical OpenAPI contract.
    application.include_router(build_entity_router(container.registry, legacy=True))

    def governed_openapi():
        if application.openapi_schema:
            return application.openapi_schema
        schema = get_openapi(
            title=application.title,
            version=application.version,
            description=application.description,
            routes=application.routes,
        )
        for path_item in schema.get("paths", {}).values():
            for operation in path_item.values():
                if isinstance(operation, dict):
                    operation.get("responses", {}).pop("422", None)
        application.openapi_schema = schema
        return schema

    application.openapi = governed_openapi

    @application.get("/", tags=["System"])
    def root():
        return {
            "name": application_settings.APP_NAME,
            "status": "running",
            "docs": "/docs",
        }

    if dependency_overrides:
        application.dependency_overrides.update(dependency_overrides)
    return application


app = create_app()
