from fastapi import APIRouter, Depends, Query

from app.api.dependencies import (
    get_authorization_policy,
    get_entity_query_service,
)
from app.schemas import EntityCollectionResponse, EntityDetailResponse, ErrorResponse
from app.security import department_access_dependency
from app.services.entity_query_service import CollectionQuery


ERROR_RESPONSES = {
    400: {"model": ErrorResponse},
    401: {"model": ErrorResponse},
    403: {"model": ErrorResponse},
    404: {"model": ErrorResponse},
    500: {"model": ErrorResponse},
    502: {"model": ErrorResponse},
}


class DynamicRouterGenerator:
    """Generate transport declarations only; all orchestration lives in services."""

    def __init__(
        self,
        registry,
        *,
        prefix: str = "/api/v1",
        include_in_schema: bool = True,
        deprecated: bool = False,
        entity_names: list[str] | None = None,
    ):
        self.registry = registry
        self.router = APIRouter(prefix=prefix, tags=["Entities"])
        self.include_in_schema = include_in_schema
        self.deprecated = deprecated
        self.entity_names = entity_names or registry.list_entities()
        self.generate()

    def generate(self):
        for entity_name in self.entity_names:
            self.router.add_api_route(
                path=f"/{entity_name}",
                endpoint=self.build_collection_endpoint(entity_name),
                methods=["GET"],
                name=f"get_{entity_name}{'_legacy' if self.deprecated else ''}",
                response_model=EntityCollectionResponse,
                responses=ERROR_RESPONSES,
                include_in_schema=self.include_in_schema,
                deprecated=self.deprecated,
            )
            self.router.add_api_route(
                path=f"/{entity_name}/{{entity_id}}",
                endpoint=self.build_detail_endpoint(entity_name),
                methods=["GET"],
                name=f"get_{entity_name}_by_id{'_legacy' if self.deprecated else ''}",
                response_model=EntityDetailResponse,
                responses=ERROR_RESPONSES,
                include_in_schema=self.include_in_schema,
                deprecated=self.deprecated,
            )

    @staticmethod
    def build_collection_endpoint(entity_name: str):
        def endpoint(
            select_: str | None = Query(None, alias="$select"),
            filter_: str | None = Query(None, alias="$filter"),
            orderby: str | None = Query(None, alias="$orderby"),
            top: int | None = Query(None, alias="$top", ge=0),
            skip: int | None = Query(None, alias="$skip", ge=0),
            count: bool = Query(False, alias="$count"),
            access_context=Depends(department_access_dependency(entity_name)),
            service=Depends(get_entity_query_service),
            policy=Depends(get_authorization_policy),
        ):
            result = service.collection(
                entity_name,
                CollectionQuery(
                    select=select_,
                    filter=filter_,
                    orderby=orderby,
                    top=top,
                    skip=skip,
                    include_total_count=count,
                ),
            )
            rows = policy.apply_field_security(
                access_context, entity_name, result.rows
            )
            return EntityCollectionResponse(
                entity=result.entity,
                provider=result.provider,
                count=len(rows),
                total_count=result.total_count,
                query={
                    "select": select_,
                    "filter": filter_,
                    "orderby": orderby,
                    "top": top,
                    "skip": skip,
                    "count": count,
                },
                data=rows,
                metadata=result.metadata,
            )

        return endpoint

    @staticmethod
    def build_detail_endpoint(entity_name: str):
        def endpoint(
            entity_id: str,
            access_context=Depends(department_access_dependency(entity_name)),
            service=Depends(get_entity_query_service),
            policy=Depends(get_authorization_policy),
        ):
            result = service.detail(entity_name, entity_id)
            row = policy.apply_field_security(
                access_context, entity_name, [result.row]
            )[0]
            return EntityDetailResponse(
                entity=result.entity,
                entity_id=result.entity_id,
                provider=result.provider,
                data=row,
                metadata=result.metadata,
            )

        return endpoint


def build_entity_router(registry, *, legacy: bool = False) -> APIRouter:
    return DynamicRouterGenerator(
        registry,
        prefix="/entities" if legacy else "/api/v1",
        include_in_schema=not legacy,
        deprecated=legacy,
    ).router
