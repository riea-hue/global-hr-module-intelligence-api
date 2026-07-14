import pytest
from pydantic import ValidationError

from app.models import (
    EntityCollectionResponse,
    EntityDetailResponse,
    ErrorResponse,
    QueryMetadataResponse,
)
from app.core.settings import Settings
from app.main import create_app
from fastapi.testclient import TestClient


def test_collection_response_model_validates_expected_payload():
    response = EntityCollectionResponse(
        entity="workers",
        provider="MemoryProvider",
        count=1,
        total_count=5,
        query=QueryMetadataResponse(select="worker_id", count=True),
        data=[{"worker_id": "W0001"}],
        metadata={"primary_key": "worker_id"},
        message="ok",
    )

    assert response.success is True
    assert response.query.select == "worker_id"


def test_detail_response_model_validates_expected_payload():
    response = EntityDetailResponse(
        success=True,
        entity="workers",
        entity_id="W0001",
        found=True,
        provider="MemoryProvider",
        data={"worker_id": "W0001"},
        metadata={"primary_key": "worker_id"},
        message="ok",
    )

    assert response.found is True
    assert response.data["worker_id"] == "W0001"


def test_error_response_model_validates_expected_payload():
    response = ErrorResponse(
        error={
            "code": "ACCESS_DENIED",
            "message": "Access denied.",
            "details": [{"entity": "workers"}],
        },
        metadata={"request_id": "test-request"},
    )

    assert response.success is False
    assert response.error.details[0]["entity"] == "workers"


def test_missing_required_fields_fail_validation():
    with pytest.raises(ValidationError):
        EntityCollectionResponse(
            provider="MemoryProvider",
            count=0,
            query=QueryMetadataResponse(),
            data=[],
            message="missing entity",
        )


def test_dynamic_router_collection_returns_success_true():
    response = TestClient(create_app(Settings(SECURITY_ENABLED=False))).get(
        "/api/v1/workers?$top=1"
    )
    assert response.status_code == 200
    assert response.json()["success"] is True
    assert response.json()["entity"] == "workers"
