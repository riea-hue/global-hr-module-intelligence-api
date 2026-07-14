from fastapi import Depends, Header, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from app.security.models import UserContext


bearer_scheme = HTTPBearer(auto_error=False)


def require_entity_access(
    entity_name: str,
    request: Request,
    authorization: str | None,
    x_department: str | None,
):
    container = request.app.state.container
    if not container.settings.SECURITY_ENABLED:
        return UserContext(
            subject_id="security-disabled",
            tenant_id=None,
            client_id=None,
            roles=frozenset({"HRIS_ADMIN"}),
            permissions=frozenset({"hr.read", "hr.sensitive.read"}),
            departments=frozenset(),
            countries=frozenset(),
            organizations=frozenset(),
            authentication_type="security-disabled",
        )

    # Never fall back to the demo header after a bearer token is presented.
    if authorization:
        context = container.authentication.authenticate_bearer(authorization)
    else:
        context = container.authentication.authenticate_demo(x_department)
    container.authorization.authorize_read(context, entity_name)
    request.state.user_context = context
    return context


def department_access_dependency(entity_name: str):
    def dependency(
        request: Request,
        credentials: HTTPAuthorizationCredentials | None = Depends(bearer_scheme),
        x_department: str | None = Header(default=None, alias="X-Department"),
    ):
        authorization = (
            f"Bearer {credentials.credentials}" if credentials else None
        )
        return require_entity_access(
            entity_name, request, authorization, x_department
        )

    return dependency
