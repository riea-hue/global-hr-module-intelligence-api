from fastapi import APIRouter, Depends

from app.api.dependencies import get_metadata_registry
from app.core.errors import EntityNotFoundError


router = APIRouter(prefix="/metadata", tags=["Metadata"])


@router.get("")
def get_metadata_summary(registry=Depends(get_metadata_registry)):
    return registry.loader.get_summary()


@router.get("/entities")
def get_entities(registry=Depends(get_metadata_registry)):
    return [
        {
            "source_table": entity.get("source_table"),
            "display_name": entity.get("display_name"),
            "domain": entity.get("domain"),
            "primary_key": entity.get("primary_key_source_column"),
            "dataverse_entity": entity.get("dataverse_entity_logical_name"),
            "column_count": entity.get("column_count"),
            "row_count": entity.get("row_count"),
        }
        for entity in registry.loader.get_entities()
    ]


@router.get("/entities/{entity_name}")
def get_entity(entity_name: str, registry=Depends(get_metadata_registry)):
    entity = registry.get(entity_name)
    if not entity:
        raise EntityNotFoundError("The requested entity was not found.")
    return {
        "entity": entity,
        "relationships": registry.get_relationships(entity_name),
    }


@router.get("/domains")
def get_domains(registry=Depends(get_metadata_registry)):
    return registry.loader.get_domains()


@router.get("/entity-names")
def get_entity_names(registry=Depends(get_metadata_registry)):
    return registry.list_entities()


@router.get("/registry/{entity_name}")
def describe_entity_from_registry(
    entity_name: str, registry=Depends(get_metadata_registry)
):
    entity = registry.describe(entity_name)
    if not entity:
        raise EntityNotFoundError("The requested entity was not found.")
    return entity
