from __future__ import annotations

from typing import Any

from app.core.errors import AuthenticationError
from app.security.models import UserContext


class AuthenticationService:
    def __init__(self, settings):
        self.settings = settings

    @staticmethod
    def _as_set(value: Any, *, split_words: bool = False) -> frozenset[str]:
        if value is None:
            return frozenset()
        if isinstance(value, str):
            if split_words:
                return frozenset(
                    part for part in value.replace(",", " ").split() if part
                )
            return frozenset({value}) if value else frozenset()
        if isinstance(value, list):
            return frozenset(str(part) for part in value if part)
        return frozenset({str(value)})

    def _decode(self, token: str) -> dict[str, Any]:
        try:
            import jwt
        except ImportError as exc:
            raise AuthenticationError(
                "Token validation support is not installed."
            ) from exc

        issuer = self.settings.entra_issuer
        audience = self.settings.ENTRA_AUDIENCE
        if not issuer or not audience:
            raise AuthenticationError("Token validation is not configured.")

        key = self.settings.JWT_PUBLIC_KEY
        if not key:
            jwks_url = self.settings.ENTRA_JWKS_URL or f"{issuer}/discovery/v2.0/keys"
            try:
                key = jwt.PyJWKClient(jwks_url).get_signing_key_from_jwt(token).key
            except Exception as exc:
                raise AuthenticationError("The access token signature is invalid.") from exc

        try:
            return jwt.decode(
                token,
                key=key,
                algorithms=[
                    item.strip()
                    for item in self.settings.JWT_ALGORITHMS.split(",")
                    if item.strip()
                ],
                audience=audience,
                issuer=issuer,
                options={"require": ["exp", "iat", "iss", "aud", "tid"]},
            )
        except Exception as exc:
            raise AuthenticationError("The access token is invalid or expired.") from exc

    def authenticate_bearer(self, authorization: str | None) -> UserContext:
        if not authorization or not authorization.startswith("Bearer "):
            raise AuthenticationError("A bearer access token is required.")
        token = authorization[7:].strip()
        if not token:
            raise AuthenticationError("A bearer access token is required.")
        claims = self._decode(token)
        subject = claims.get("oid") or claims.get("sub")
        if not subject:
            raise AuthenticationError("The access token is missing caller identity.")
        permissions = self._as_set(claims.get("scp"), split_words=True)
        roles = self._as_set(claims.get("roles"))
        if not permissions and not roles:
            raise AuthenticationError("The access token has no delegated scope or app role.")
        return UserContext(
            subject_id=str(subject),
            tenant_id=claims.get("tid"),
            client_id=claims.get("azp") or claims.get("appid"),
            roles=roles,
            permissions=permissions,
            departments=self._as_set(
                claims.get("departments") or claims.get("department")
            ),
            countries=self._as_set(claims.get("countries")),
            organizations=self._as_set(claims.get("organizations")),
            authentication_type="entra",
        )

    def authenticate_demo(self, department: str | None) -> UserContext:
        if not self.settings.demo_mode_active:
            raise AuthenticationError("A bearer access token is required.")
        if not department:
            raise AuthenticationError("Missing required header: X-Department")
        return UserContext(
            subject_id="synthetic-demo-user",
            tenant_id=None,
            client_id=None,
            roles=frozenset({"SYNTHETIC_DATA_DEMO"}),
            permissions=frozenset({"demo.entity.read"}),
            departments=frozenset({department}),
            countries=frozenset(),
            organizations=frozenset(),
            authentication_type="demo-header",
        )
