class MetadataIntelligence:
    def __init__(self, registry=None, provider_name: str = "memory"):
        if registry is None:
            from app.metadata.entity_registry import EntityRegistry

            registry = EntityRegistry()
        self.registry = registry
        self.provider_name = provider_name

    def _get_entity(self, entity_name: str) -> dict:
        entity = self.registry.get(entity_name)
        if not entity:
            raise ValueError(f"Unknown entity: {entity_name}")

        return entity

    def _get_columns(self, entity_name: str) -> list[dict]:
        return self.registry.get_columns(entity_name)

    def explain_entity(self, entity_name: str) -> dict:
        entity = self._get_entity(entity_name)
        columns = self._get_columns(entity_name)
        relationships = self.registry.get_relationships(entity_name)

        sensitive_fields = [
            column.get("source_column")
            for column in columns
            if column.get("sensitivity_label")
            and column.get("sensitivity_label") != "Internal"
        ]
        lookup_fields = [
            column.get("source_column")
            for column in columns
            if column.get("is_lookup_candidate")
        ]

        return {
            "entity": entity_name,
            "purpose": (
                f"{entity.get('display_name', entity_name)} supports the "
                f"{entity.get('domain')} HR domain and is owned by "
                f"{entity.get('owner_team')}."
            ),
            "domain": entity.get("domain"),
            "owner_team": entity.get("owner_team"),
            "primary_key": entity.get("primary_key_source_column"),
            "sensitive_fields": sensitive_fields,
            "lookup_fields": lookup_fields,
            "relationship_summary": {
                "count": len(relationships),
                "targets": sorted(
                    {
                        relationship.get("target_table")
                        for relationship in relationships
                        if relationship.get("source_table") == entity_name
                    }
                    | {
                        relationship.get("source_table")
                        for relationship in relationships
                        if relationship.get("target_table") == entity_name
                    }
                ),
            },
            "recommended_api_usage": {
                "collection": f"/api/v1/{entity_name}",
                "detail": f"/api/v1/{entity_name}/{{{entity.get('primary_key_source_column')}}}",
                "query_options": [
                    "$select",
                    "$filter",
                    "$orderby",
                    "$top",
                    "$skip",
                    "$count",
                ],
            },
        }

    def summarize_domain(self, domain_name: str) -> dict:
        domain = self._find_domain(domain_name)
        if not domain:
            raise ValueError(f"Unknown domain: {domain_name}")

        entities = [
            entity
            for entity in self.registry.loader.get_entities()
            if entity.get("domain", "").casefold()
            == domain.get("domain", "").casefold()
        ]

        return {
            "domain": domain.get("domain"),
            "owner_team": domain.get("owner_team"),
            "allowed_departments": domain.get("allowed_departments", []),
            "entity_count": len(entities),
            "entities": [entity.get("source_table") for entity in entities],
        }

    def explain_relationships(self, entity_name: str) -> dict:
        self._get_entity(entity_name)

        return {
            "entity": entity_name,
            "relationships": self.registry.get_relationships(entity_name),
        }

    def generate_query_plan(self, entity_name: str) -> dict:
        entity = self._get_entity(entity_name)
        columns = self._get_columns(entity_name)
        relationships = self.registry.get_relationships(entity_name)
        source_columns = [column.get("source_column") for column in columns]
        lookup_columns = [
            column.get("source_column")
            for column in columns
            if column.get("is_lookup_candidate")
        ]
        primary_key = entity.get("primary_key_source_column")

        return {
            "entity": entity_name,
            "source": self._provider_label(),
            "primary_key": primary_key,
            "selectable_fields": source_columns,
            "filterable_fields": source_columns,
            "expandable_relationships": relationships,
            "security_domain": entity.get("domain"),
            "recommended_indexes": [primary_key, *lookup_columns],
        }

    def _find_domain(self, domain_name: str) -> dict | None:
        for domain in self.registry.loader.get_domains():
            if domain.get("domain", "").casefold() == domain_name.casefold():
                return domain

        return None

    def _provider_label(self) -> str:
        if self.provider_name.lower() == "dataverse":
            return "DataverseProvider"

        return "MemoryProvider"
