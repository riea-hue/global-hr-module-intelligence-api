from app.metadata.entity_registry import EntityRegistry
from app.metadata.metadata_loader import MetadataLoader
from app.security.security_service import SecurityService


def _service():
    return SecurityService(EntityRegistry(MetadataLoader()))


def test_hris_admin_can_access_workers():
    assert _service().can_access_entity("HRIS Admin", "workers") is True


def test_talent_acquisition_can_access_applications():
    assert _service().can_access_entity("Talent Acquisition", "applications") is True


def test_payroll_can_access_payroll_results():
    assert _service().can_access_entity("Payroll", "payroll_results") is True


def test_payroll_cannot_access_applications():
    assert _service().can_access_entity("Payroll", "applications") is False
