import pytest
from fastapi import HTTPException

from app.security.security_dependencies import require_department_access
from app.security.security_service import SecurityService


def test_hris_admin_can_access_workers():
    service = SecurityService()

    assert service.can_access_entity("HRIS Admin", "workers") is True


def test_talent_acquisition_can_access_applications():
    service = SecurityService()

    assert service.can_access_entity("Talent Acquisition", "applications") is True


def test_payroll_can_access_payroll_results():
    service = SecurityService()

    assert service.can_access_entity("Payroll", "payroll_results") is True


def test_payroll_cannot_access_applications():
    service = SecurityService()

    assert service.can_access_entity("Payroll", "applications") is False


def test_missing_department_is_rejected_when_security_enabled(monkeypatch):
    monkeypatch.setattr("app.core.settings.settings.SECURITY_ENABLED", True)

    with pytest.raises(HTTPException) as error:
        require_department_access("workers", None)

    assert error.value.status_code == 401


def test_security_disabled_allows_access(monkeypatch):
    monkeypatch.setattr("app.core.settings.settings.SECURITY_ENABLED", False)

    context = require_department_access("workers", None)

    assert context["authorized"] is True
    assert context["security_enabled"] is False
