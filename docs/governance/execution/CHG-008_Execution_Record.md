# CHG-008 Execution Record

Bearer tokens are validated for signature, issuer, audience, expiry, issued-at time,
tenant, and caller identity. Delegated scopes require governed department mapping;
application callers require app roles. Policy is centralized and default-deny.
Sensitive metadata fields are omitted without explicit permission. `X-Department` is
accepted only in explicit non-production demo mode, and invalid tokens never fall back.

Local RSA-signed security tests pass. Production remains gated on Entra tenant values,
app registration, real roles/scopes, representative tokens, directory mapping, and
human security review.
