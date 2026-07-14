from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_missing_department_header():
    response = client.get("/entities/absence_plans?$top=1")
    data = response.json()

    assert data["success"] is False
    assert data["error"]["code"] == "AUTHENTICATION_REQUIRED"
    assert data["error"]["message"] == "Missing required header: X-Department"


def test_absence_plans_allowed_access():
    response = client.get(
        "/entities/absence_plans?$top=3&$count=true",
        headers={"X-Department": "HR Data Governance"},
    )

    data = response.json()

    assert response.status_code == 200
    assert data["success"] is True
    assert data["entity"] == "absence_plans"
    assert data["count"] == 3
    assert data["total_count"] == 3


def test_total_count_is_null_without_count_request():
    response = client.get(
        "/api/v1/absence_plans?$top=1",
        headers={"X-Department": "HR Data Governance"},
    )
    assert response.status_code == 200
    assert response.json()["count"] == 1
    assert response.json()["total_count"] is None


def test_odata_select():
    response = client.get(
        "/entities/absence_plans?$select=absence_plan_id,country&$top=2",
        headers={"X-Department": "HR Data Governance"},
    )

    data = response.json()

    assert response.status_code == 200
    assert data["success"] is True
    assert len(data["data"]) == 2

    for row in data["data"]:
        assert set(row.keys()) == {"absence_plan_id", "country"}
