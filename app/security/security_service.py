from app.core.services import entity_registry


class SecurityService:
    def __init__(self, registry=entity_registry):
        self.registry = registry

    def get_entity_domain(self, entity_name: str) -> str | None:
        return self.registry.get_domain(entity_name)

    def get_allowed_departments(self, entity_name: str) -> list[str]:
        entity = self.registry.get(entity_name)
        if not entity:
            return []

        allowed = list(entity.get("allowed_departments", []))
        csv_file = entity.get("csv_file")
        domain = entity.get("domain")

        for profile in self.registry.loader.department_access.get("departments", []):
            files = profile.get("csv_files", [])
            domains = profile.get("domains", [])
            if (
                "*" in files
                or csv_file in files
                or "All" in domains
                or domain in domains
            ):
                department = profile.get("department")
                if department and department not in allowed:
                    allowed.append(department)

        return allowed

    def can_access_entity(self, department: str, entity_name: str) -> bool:
        if not department or not self.registry.exists(entity_name):
            return False

        normalized_department = department.casefold()
        return any(
            allowed_department.casefold() == normalized_department
            for allowed_department in self.get_allowed_departments(entity_name)
        )
