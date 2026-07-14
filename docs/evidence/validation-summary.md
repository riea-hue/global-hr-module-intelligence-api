# Validation Evidence Summary

Evidence date: `2026-07-14`

| Control | Result | Coverage |
|---|---|---|
| Pytest baseline | 41 passed | Pre-change behavior |
| Final layered pytest | 60 passed | Unit, repository, service, query, schema, contract, security, integration, smoke |
| Generated API validator | Passed, 41/41 entities | Metadata, CSV, key, generated model/router import, app import |
| Ruff | Required by CI | `app`, `tests`, `engine`, `scripts` |
| OpenAPI snapshot | Governed | Canonical routes, schemas, bearer scheme, count nullability, error responses |
| Route contract | Passed | All 41 canonical collection/detail paths; legacy hidden; unique operation IDs |
| Security matrix | Passed | Valid/invalid JWT, delegated mapping, app role, demo isolation, field masking |
| Application isolation | Passed | Separate containers, registries, overrides, and settings |
| Whitespace check | Passed | `git diff --check` |

Production Entra activation and external Dataverse integration require external
configuration and are not represented as locally passed controls.
