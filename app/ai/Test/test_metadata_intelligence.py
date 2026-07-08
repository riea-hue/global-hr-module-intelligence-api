import pytest

from app.ai.metadata_intelligence import MetadataIntelligence


def test_explain_workers_includes_primary_key_worker_id():
    intelligence = MetadataIntelligence()

    result = intelligence.explain_entity("workers")

    assert result["primary_key"] == "worker_id"


def test_query_plan_workers_includes_selectable_fields():
    intelligence = MetadataIntelligence()

    result = intelligence.generate_query_plan("workers")

    assert "worker_id" in result["selectable_fields"]
    assert result["primary_key"] == "worker_id"


def test_relationships_workers_returns_relationship_list():
    intelligence = MetadataIntelligence()

    result = intelligence.explain_relationships("workers")

    assert result["entity"] == "workers"
    assert len(result["relationships"]) > 0


def test_unknown_entity_returns_controlled_error():
    intelligence = MetadataIntelligence()

    with pytest.raises(ValueError, match="Unknown entity"):
        intelligence.explain_entity("unknown_entity")
