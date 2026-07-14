from fastapi.testclient import TestClient

from app.core.settings import Settings
from app.main import create_app


def test_application_instances_have_isolated_containers_and_overrides():
    first = create_app(Settings(APP_NAME="First"))
    second = create_app(Settings(APP_NAME="Second"))
    assert first.state.container is not second.state.container
    assert first.state.container.registry is not second.state.container.registry
    first.dependency_overrides[object] = lambda: None
    assert object not in second.dependency_overrides
    assert TestClient(first).get("/health").json()["application"] == "First"
    assert TestClient(second).get("/health").json()["application"] == "Second"


def test_import_and_factory_do_not_create_external_connections():
    app = create_app(Settings(PROVIDER="memory"))
    assert app.state.container.provider.name == "memory"
