from fastapi import APIRouter, HTTPException, Query

from app.ai import MetadataIntelligence, SemanticSearch


router = APIRouter(prefix="/ai", tags=["AI Metadata Intelligence"])

metadata_intelligence = MetadataIntelligence()
semantic_search = SemanticSearch()


def _success(data: dict | list, message: str) -> dict:
    return {
        "success": True,
        "data": data,
        "message": message,
    }


def _not_found(error: ValueError) -> HTTPException:
    return HTTPException(
        status_code=404,
        detail={
            "error": str(error),
            "details": {},
        },
    )


@router.get("/entities/search")
def search_entities(q: str = Query(..., min_length=1)):
    return _success(
        semantic_search.search_entities(q),
        "Metadata search completed.",
    )


@router.get("/entities/{entity_name}/explain")
def explain_entity(entity_name: str):
    try:
        data = metadata_intelligence.explain_entity(entity_name)
    except ValueError as error:
        raise _not_found(error) from error

    return _success(data, "Entity explanation generated.")


@router.get("/domains/{domain_name:path}/summary")
def summarize_domain(domain_name: str):
    try:
        data = metadata_intelligence.summarize_domain(domain_name)
    except ValueError as error:
        raise _not_found(error) from error

    return _success(data, "Domain summary generated.")


@router.get("/relationships/{entity_name}")
def explain_relationships(entity_name: str):
    try:
        data = metadata_intelligence.explain_relationships(entity_name)
    except ValueError as error:
        raise _not_found(error) from error

    return _success(data, "Relationship explanation generated.")


@router.get("/query-plan/{entity_name}")
def generate_query_plan(entity_name: str):
    try:
        data = metadata_intelligence.generate_query_plan(entity_name)
    except ValueError as error:
        raise _not_found(error) from error

    return _success(data, "Query plan generated.")
