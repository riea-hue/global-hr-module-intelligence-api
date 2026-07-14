from fastapi.testclient import TestClient

from app.main import create_app


HEADERS = {"X-Department": "HR Data Governance"}


def test_canonical_routes_cover_all_metadata_entities():
    app = create_app()
    paths = app.openapi()["paths"]
    for entity_name in app.state.container.registry.list_entities():
        assert f"/api/v1/{entity_name}" in paths
        assert f"/api/v1/{entity_name}/{{entity_id}}" in paths
        assert f"/entities/{entity_name}" not in paths


def test_operation_ids_and_method_paths_are_unique():
    app = create_app()
    operations = []
    for path_item in app.openapi()["paths"].values():
        for method, operation in path_item.items():
            if method in {"get", "post", "put", "patch", "delete"}:
                operations.append(operation["operationId"])
    assert len(operations) == len(set(operations))


def test_canonical_and_legacy_paths_are_compatible():
    client = TestClient(create_app())
    canonical = client.get("/api/v1/absence_plans?$top=1", headers=HEADERS)
    legacy = client.get("/entities/absence_plans?$top=1", headers=HEADERS)
    assert canonical.status_code == legacy.status_code == 200
    assert canonical.json() == legacy.json()


def test_missing_record_uses_404_error_envelope():
    response = TestClient(create_app()).get(
        "/api/v1/workers/DOES_NOT_EXIST", headers=HEADERS
    )
    body = response.json()
    assert response.status_code == 404
    assert body["error"]["code"] == "RECORD_NOT_FOUND"
    assert body["metadata"]["request_id"]
    assert "X-Request-ID" in response.headers


def test_malformed_query_is_a_sanitized_client_error():
    response = TestClient(create_app()).get(
        "/api/v1/workers?$filter=worker_status contains 'Active'", headers=HEADERS
    )
    assert response.status_code == 400
    assert response.json()["error"]["code"] == "INVALID_QUERY"


def test_openapi_declares_nullable_total_count_and_error_schema():
    document = create_app().openapi()
    schema = document["components"]["schemas"]
    total_count = schema["EntityCollectionResponse"]["properties"]["total_count"]
    assert any(item.get("type") == "null" for item in total_count["anyOf"])
    assert "ErrorResponse" in schema
    assert document["components"]["securitySchemes"]["HTTPBearer"]["scheme"] == "bearer"
    for path_item in document["paths"].values():
        for operation in path_item.values():
            if isinstance(operation, dict):
                assert "422" not in operation.get("responses", {})
