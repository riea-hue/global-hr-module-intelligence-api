from __future__ import annotations

from typing import Any


class ApplicationError(Exception):
    code = "APPLICATION_ERROR"
    status_code = 500
    retryable = False

    def __init__(self, message: str, *, details: list[dict[str, Any]] | None = None):
        super().__init__(message)
        self.message = message
        self.details = details or []


class InvalidQueryError(ApplicationError):
    code = "INVALID_QUERY"
    status_code = 400


class AuthenticationError(ApplicationError):
    code = "AUTHENTICATION_REQUIRED"
    status_code = 401


class AuthorizationError(ApplicationError):
    code = "ACCESS_DENIED"
    status_code = 403


class EntityNotFoundError(ApplicationError):
    code = "ENTITY_NOT_FOUND"
    status_code = 404


class RecordNotFoundError(ApplicationError):
    code = "RECORD_NOT_FOUND"
    status_code = 404


class ProviderApplicationError(ApplicationError):
    code = "PROVIDER_FAILURE"
    status_code = 502
    retryable = True
