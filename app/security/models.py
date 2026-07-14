from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class UserContext:
    subject_id: str
    tenant_id: str | None
    client_id: str | None
    roles: frozenset[str]
    permissions: frozenset[str]
    departments: frozenset[str]
    countries: frozenset[str]
    organizations: frozenset[str]
    authentication_type: str

    @property
    def is_application(self) -> bool:
        return bool(self.client_id) and not self.permissions
