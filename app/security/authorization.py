from __future__ import annotations

import logging
from typing import Any

from app.core.errors import AuthorizationError


logger = logging.getLogger(__name__)


class AuthorizationPolicy:
    def __init__(self, registry, security_service):
        self.registry = registry
        self.security_service = security_service

    def authorize_read(self, context, entity_name: str) -> None:
        allowed = False
        if context.authentication_type == "demo-header":
            allowed = any(
                self.security_service.can_access_entity(department, entity_name)
                for department in context.departments
            )
        else:
            entity = self.registry.get(entity_name)
            if entity:
                domain_permission = (
                    str(entity.get("domain", ""))
                    .casefold()
                    .replace(" & ", ".")
                    .replace(" / ", ".")
                    .replace(" ", ".")
                    + ".read"
                )
                app_role_allowed = bool(
                    {"HRIS_ADMIN", "HR_DATA_GOVERNANCE", "HR_READER", "ENTITY_READER"}
                    & context.roles
                )
                permission_allowed = bool(
                    {"hr.read", "entity.read", f"{entity_name}.read", domain_permission}
                    & context.permissions
                )
                department_allowed = bool(context.departments) and any(
                    self.security_service.can_access_entity(department, entity_name)
                    for department in context.departments
                )
                # Delegated callers require a governed department mapping;
                # app-only callers are authorized through application roles.
                allowed = app_role_allowed or (permission_allowed and department_allowed)

        logger.info(
            "authorization_decision subject=%s entity=%s decision=%s auth_type=%s",
            context.subject_id,
            entity_name,
            "allow" if allowed else "deny",
            context.authentication_type,
        )
        if not allowed:
            raise AuthorizationError("Access to the requested entity is denied.")

    def apply_field_security(
        self, context, entity_name: str, rows: list[dict[str, Any]]
    ) -> list[dict[str, Any]]:
        if "hr.sensitive.read" in context.permissions or "HRIS_ADMIN" in context.roles:
            return [dict(row) for row in rows]
        entity = self.registry.get(entity_name) or {}
        restricted = {
            attribute.get("source_column")
            for attribute in entity.get("attributes", [])
            if any(
                marker in str(attribute.get("sensitivity_label", "")).casefold()
                for marker in ("confidential", "restricted", "pii")
            )
        }
        return [
            {key: value for key, value in row.items() if key not in restricted}
            for row in rows
        ]
