from fastapi import Header, HTTPException

from app.core.settings import settings
from app.security.security_service import SecurityService


security_service = SecurityService()


def require_department_access(
    entity_name: str,
    x_department: str | None = Header(default=None, alias="X-Department"),
) -> dict:
    if not settings.SECURITY_ENABLED:
        return {
            "department": x_department or settings.DEFAULT_DEPARTMENT,
            "entity": entity_name,
            "authorized": True,
            "security_enabled": False,
        }

    if not x_department:
        raise HTTPException(
            status_code=401,
            detail={
                "error": "Missing required header: X-Department",
                "details": {"entity": entity_name},
            },
        )

    if not security_service.can_access_entity(x_department, entity_name):
        raise HTTPException(
            status_code=403,
            detail={
                "error": "Access denied.",
                "details": {
                    "department": x_department,
                    "entity": entity_name,
                },
            },
        )

    return {
        "department": x_department,
        "entity": entity_name,
        "authorized": True,
        "security_enabled": True,
    }


def department_access_dependency(entity_name: str):
    def dependency(
        x_department: str | None = Header(default=None, alias="X-Department"),
    ) -> dict:
        return require_department_access(entity_name, x_department)

    return dependency
