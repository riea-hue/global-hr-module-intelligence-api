from app.ai.semantic_search import SemanticSearch


def test_search_worker_returns_workers():
    search = SemanticSearch()

    results = search.search_entities("worker")

    assert any(result["entity"] == "workers" for result in results)
