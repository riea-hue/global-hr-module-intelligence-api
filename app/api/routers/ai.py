from fastapi import APIRouter, Depends, Query

from app.ai import MetadataIntelligence, SemanticSearch
from app.api.dependencies import get_metadata_registry, get_settings
from app.core.errors import EntityNotFoundError


router = APIRouter(prefix="/ai", tags=["AI Metadata Intelligence"])


def _success(data: dict | list, message: str) -> dict:
    return {"success": True, "data": data, "message": message}


def _translate_not_found(error: ValueError):
    raise EntityNotFoundError("The requested metadata resource was not found.") from error


@router.get("/entities/search")
def search_entities(q: str = Query(..., min_length=1), registry=Depends(get_metadata_registry)):
    return _success(SemanticSearch(registry).search_entities(q), "Metadata search completed.")


@router.get("/entities/{entity_name}/explain")
def explain_entity(
    entity_name: str,
    registry=Depends(get_metadata_registry),
    settings=Depends(get_settings),
):
    try:
        data = MetadataIntelligence(registry, settings.PROVIDER).explain_entity(entity_name)
    except ValueError as error:
        _translate_not_found(error)
    return _success(data, "Entity explanation generated.")


@router.get("/domains/{domain_name:path}/summary")
def summarize_domain(
    domain_name: str,
    registry=Depends(get_metadata_registry),
    settings=Depends(get_settings),
):
    try:
        data = MetadataIntelligence(registry, settings.PROVIDER).summarize_domain(domain_name)
    except ValueError as error:
        _translate_not_found(error)
    return _success(data, "Domain summary generated.")


@router.get("/relationships/{entity_name}")
def explain_relationships(
    entity_name: str,
    registry=Depends(get_metadata_registry),
    settings=Depends(get_settings),
):
    try:
        data = MetadataIntelligence(registry, settings.PROVIDER).explain_relationships(entity_name)
    except ValueError as error:
        _translate_not_found(error)
    return _success(data, "Relationship explanation generated.")


@router.get("/query-plan/{entity_name}")
def generate_query_plan(
    entity_name: str,
    registry=Depends(get_metadata_registry),
    settings=Depends(get_settings),
):
    try:
        data = MetadataIntelligence(registry, settings.PROVIDER).generate_query_plan(entity_name)
    except ValueError as error:
        _translate_not_found(error)
    return _success(data, "Query plan generated.")
