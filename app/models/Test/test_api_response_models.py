import pytest
from pydantic import ValidationError

from app.models import (
    EntityCollectionResponse,
    EntityDetailResponse,
    ErrorResponse,
    QueryMetadataResponse,
)
from app.generators.router_generator import DynamicRouterGenerator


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
        error="Access denied.",
        details={"entity": "workers"},
    )

    assert response.success is False
    assert response.details["entity"] == "workers"


def test_missing_required_fields_fail_validation():
    with pytest.raises(ValidationError):
        EntityCollectionResponse(
            provider="MemoryProvider",
            count=0,
            query=QueryMetadataResponse(),
            data=[],
            message="missing entity",
        )


def test_dynamic_router_collection_returns_success_true(monkeypatch):
    monkeypatch.setattr("app.core.settings.settings.SECURITY_ENABLED", False)
    endpoint = DynamicRouterGenerator().build_collection_endpoint("workers")

    response = endpoint(
        select_=None,
        filter_=None,
        orderby=None,
        top=None,
        skip=None,
        count=False,
        access_context={"authorized": True},
    )

    assert response["success"] is True
    assert response["entity"] == "workers"
