class SemanticSearch:
    def __init__(self, registry=None):
        if registry is None:
            from app.metadata.entity_registry import EntityRegistry

            registry = EntityRegistry()
        self.registry = registry

    def search_entities(self, query: str) -> list[dict]:
        terms = [term.casefold() for term in query.split() if term.strip()]
        if not terms:
            return []

        results = []
        for entity in self.registry.loader.get_entities():
            score, matched_fields = self._score_entity(entity, terms)
            if score <= 0:
                continue

            relationships = self.registry.get_relationships(entity.get("source_table"))
            results.append(
                {
                    "entity": entity.get("source_table"),
                    "display_name": entity.get("display_name"),
                    "domain": entity.get("domain"),
                    "owner_team": entity.get("owner_team"),
                    "score": score,
                    "matched_fields": matched_fields,
                    "relationships": relationships,
                }
            )

        return sorted(results, key=lambda result: (-result["score"], result["entity"]))

    def _score_entity(self, entity: dict, terms: list[str]) -> tuple[int, list[str]]:
        searchable_values = {
            "source_table": entity.get("source_table", ""),
            "display_name": entity.get("display_name", ""),
            "domain": entity.get("domain", ""),
            "owner_team": entity.get("owner_team", ""),
            "columns": " ".join(
                column.get("source_column", "")
                for column in entity.get("attributes", [])
            ),
            "relationships": " ".join(
                self._relationship_terms(entity.get("source_table"))
            ),
        }

        score = 0
        matched_fields = []
        for field_name, value in searchable_values.items():
            normalized_value = value.casefold()
            field_score = sum(1 for term in terms if term in normalized_value)
            if field_score:
                score += field_score
                matched_fields.append(field_name)

        return score, matched_fields

    def _relationship_terms(self, entity_name: str | None) -> list[str]:
        if not entity_name:
            return []

        terms = []
        for relationship in self.registry.get_relationships(entity_name):
            terms.extend(
                [
                    relationship.get("source_table", ""),
                    relationship.get("source_column", ""),
                    relationship.get("target_table", ""),
                    relationship.get("target_column", ""),
                ]
            )

        return terms
