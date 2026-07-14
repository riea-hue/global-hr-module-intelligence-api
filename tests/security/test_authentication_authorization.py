from datetime import UTC, datetime, timedelta

import jwt
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from fastapi.testclient import TestClient

from app.core.settings import Settings
from app.main import create_app


ISSUER = "https://login.microsoftonline.com/test-tenant/v2.0"
AUDIENCE = "api://global-hr"


def _keys():
    key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    private = key.private_bytes(
        serialization.Encoding.PEM,
        serialization.PrivateFormat.PKCS8,
        serialization.NoEncryption(),
    )
    public = key.public_key().public_bytes(
        serialization.Encoding.PEM,
        serialization.PublicFormat.SubjectPublicKeyInfo,
    )
    return private.decode(), public.decode()


def _client():
    private, public = _keys()
    settings = Settings(
        ENVIRONMENT="test",
        DEMO_MODE=False,
        ENTRA_ISSUER=ISSUER,
        ENTRA_AUDIENCE=AUDIENCE,
        JWT_PUBLIC_KEY=public,
    )
    return TestClient(create_app(settings)), private


def _token(private, **overrides):
    now = datetime.now(UTC)
    claims = {
        "oid": "caller-1",
        "tid": "test-tenant",
        "iss": ISSUER,
        "aud": AUDIENCE,
        "iat": now,
        "nbf": now - timedelta(seconds=1),
        "exp": now + timedelta(minutes=5),
        "scp": "hr.read",
        "department": "HR Data Governance",
    }
    claims.update(overrides)
    return jwt.encode(claims, private, algorithm="RS256")


def test_valid_delegated_token_is_accepted():
    client, private = _client()
    response = client.get(
        "/api/v1/absence_plans?$top=1",
        headers={"Authorization": f"Bearer {_token(private)}"},
    )
    assert response.status_code == 200


def test_delegated_token_without_department_mapping_is_denied():
    client, private = _client()
    response = client.get(
        "/api/v1/absence_plans",
        headers={"Authorization": f"Bearer {_token(private, department=None)}"},
    )
    assert response.status_code == 403


def test_application_role_is_accepted_without_department():
    client, private = _client()
    token = _token(private, scp=None, department=None, roles=["HR_READER"], azp="app-1")
    response = client.get(
        "/api/v1/absence_plans?$top=1",
        headers={"Authorization": f"Bearer {token}"},
    )
    assert response.status_code == 200


def test_invalid_token_never_falls_back_to_demo_header():
    client, _ = _client()
    response = client.get(
        "/api/v1/absence_plans",
        headers={"Authorization": "Bearer invalid", "X-Department": "HR Data Governance"},
    )
    assert response.status_code == 401


def test_demo_header_is_rejected_in_production():
    settings = Settings(ENVIRONMENT="production", DEMO_MODE=True)
    response = TestClient(create_app(settings)).get(
        "/api/v1/absence_plans", headers={"X-Department": "HR Data Governance"}
    )
    assert response.status_code == 401


def test_sensitive_fields_require_explicit_permission():
    client, private = _client()
    basic = client.get(
        "/api/v1/absence_plans?$top=1",
        headers={"Authorization": f"Bearer {_token(private)}"},
    ).json()["data"][0]
    privileged = client.get(
        "/api/v1/absence_plans?$top=1",
        headers={
            "Authorization": f"Bearer {_token(private, scp='hr.read hr.sensitive.read')}"
        },
    ).json()["data"][0]
    assert "absence_plan_name" not in basic
    assert "absence_plan_name" in privileged
