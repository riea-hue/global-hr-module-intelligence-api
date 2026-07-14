from fastapi import Request


def get_settings(request: Request):
    return request.app.state.container.settings


def get_metadata_registry(request: Request):
    return request.app.state.container.registry


def get_provider(request: Request):
    return request.app.state.container.provider


def get_entity_repository(request: Request):
    return request.app.state.container.repository


def get_entity_query_service(request: Request):
    return request.app.state.container.query_service


def get_authorization_policy(request: Request):
    return request.app.state.container.authorization
