from fastapi import APIRouter, Depends, Query

from app.core.services import entity_registry
from app.models import (
    EntityCollectionResponse,
    EntityDetailResponse,
    QueryMetadataResponse,
)
from app.query import QueryEngine, QueryParams
from app.providers.provider_factory import ProviderFactory
from app.security import department_access_dependency


class DynamicRouterGenerator:
    def __init__(self):
        self.provider = ProviderFactory.get_provider()
        self.query_engine = QueryEngine()

        self.router = APIRouter(
            prefix="/entities",
            tags=["Entities"],
        )

        self.generate()

    def generate(self):
        for entity_name in entity_registry.list_entities():
            self.router.add_api_route(
                path=f"/{entity_name}",
                endpoint=self.build_collection_endpoint(entity_name),
                methods=["GET"],
                name=f"get_{entity_name}",
            )

            self.router.add_api_route(
                path=f"/{entity_name}/{{entity_id}}",
                endpoint=self.build_detail_endpoint(entity_name),
                methods=["GET"],
                name=f"get_{entity_name}_by_id",
            )

    def build_collection_endpoint(self, entity_name: str):
        def endpoint(
            select_: str | None = Query(None, alias="$select"),
            filter_: str | None = Query(None, alias="$filter"),
            orderby: str | None = Query(None, alias="$orderby"),
            top: int | None = Query(None, alias="$top"),
            skip: int | None = Query(None, alias="$skip"),
            count: bool | None = Query(False, alias="$count"),
            access_context: dict = Depends(department_access_dependency(entity_name)),
        ):
            metadata = entity_registry.describe(entity_name)
            rows = self.provider.get_all(entity_name)
            print(f"[DEBUG] entity={entity_name}, rows={len(rows)}")

            query = QueryParams(
                select=select_,
                filter=filter_,
                orderby=orderby,
                top=top,
                skip=skip,
                count=bool(count),
            )
            result = self.query_engine.execute(rows, query)

            response = EntityCollectionResponse(
                entity=entity_name,
                provider=self.provider.__class__.__name__,
                count=result.count,
                total_count=result.total_count,
                query=QueryMetadataResponse(
                    select=select_,
                    filter=filter_,
                    orderby=orderby,
                    top=top,
                    skip=skip,
                    count=bool(count),
                ),
                data=result.rows,
                metadata=metadata,
                message="Dynamic collection endpoint generated from metadata.",
            )

            return response.model_dump()

        return endpoint

    def build_detail_endpoint(self, entity_name: str):
        def endpoint(
            entity_id: str,
            access_context: dict = Depends(department_access_dependency(entity_name)),
        ):
            metadata = entity_registry.describe(entity_name)
            row = self.provider.get_by_id(entity_name, entity_id)

            if row is None:
                return EntityDetailResponse(
                    success=False,
                    entity=entity_name,
                    entity_id=entity_id,
                    found=False,
                    provider=self.provider.__class__.__name__,
                    data=None,
                    metadata=metadata,
                    message="Record not found.",
                ).model_dump()

            return EntityDetailResponse(
                success=True,
                entity=entity_name,
                entity_id=entity_id,
                found=True,
                provider=self.provider.__class__.__name__,
                data=row,
                metadata=metadata,
                message="Dynamic detail endpoint generated from metadata.",
            ).model_dump()

        return endpoint


dynamic_router = DynamicRouterGenerator().router
