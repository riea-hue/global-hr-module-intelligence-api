# Change Execution Detail Register — CHG-000 through CHG-011

## Register control

**Section confidence: HIGH**

- `[DIRECTLY_RECORDED]` Repository: `global-hr-module-intelligence-api`.
- `[RECOVERED_FROM_GIT]` Current branch: `feature/CHG-000-011-governed-modernization`.
- `[RECOVERED_FROM_GIT]` Current base HEAD: `5b99df1794524f90d0ba109438d58f75cd8f1b2f`.
- `[RECOVERED_FROM_GIT]` The current implementation is not committed; it exists in the working tree above the base HEAD.
- `[DIRECTLY_RECORDED]` Register reconstruction date: `2026-07-14`.
- `[NOT_AVAILABLE]` No artifact named `Change Execution Detail Register template` was found in the repository or the referenced governance source directory.
- `[DIRECTLY_RECORDED]` `Implementation_Governance_Template_Execution_Findings_EN.md` is an execution-findings note, not a populated change-detail template.
- `[RECONSTRUCTED]` This register uses the lifecycle, evidence, decision, human-review, dependency, rollback, variance, and confidence fields required by that findings note and the v1.2 governance register.
- `[DIRECTLY_RECORDED]` The immutable `Initial State`, `Request`, and `Expected Final State` text for every Change ID is incorporated by reference from `docs/governance/# Implementation Governance Register — P.md`; this detail register does not rewrite those planning fields.

## Provenance classification

**Section confidence: HIGH**

- `[DIRECTLY_RECORDED]` means the statement is explicit in a governance or execution artifact, or was recorded by the current validation run.
- `[RECOVERED_FROM_GIT]` means the statement is supported by Git commits, tree content, status, diff, branch data, or reflog.
- `[RECOVERED_FROM_EVIDENCE]` means the statement is supported by an evidence file, checksum, OpenAPI snapshot, or validation artifact.
- `[RECONSTRUCTED]` means the statement is derived by inspecting the current final implementation without claiming historical timing.
- `[INFERRED]` means the statement is a reasoned interpretation not explicitly documented as a fact.
- `[NOT_AVAILABLE]` means the information cannot be proven from the inspected materials.

## Source and evidence index

**Section confidence: HIGH**

| Source | Provenance | Use |
|---|---|---|
| Repository planning/execution register | `DIRECTLY_RECORDED` | Planned and stated final states, gates, validation claims |
| Source v1.2 governance register | `DIRECTLY_RECORDED` | Earlier lifecycle status, dependencies, decisions, approvals, issues |
| Codex phased execution plan | `DIRECTLY_RECORDED` | Planned files, controls, acceptance criteria, rollback guidance |
| Security Design Decision | `DIRECTLY_RECORDED` | Prototype security approval and production conditions |
| Git log and reflog | `RECOVERED_FROM_GIT` | Baseline commit history and branch creation event |
| Current Git status and diff | `RECOVERED_FROM_GIT` | Current changed/deleted/untracked artifacts; no chronology |
| `docs/evidence/CHG-000/baseline.md` | `RECOVERED_FROM_EVIDENCE` | Baseline runtime, test, route, and dependency observations |
| `docs/evidence/CHG-003-workers-after.json` | `RECOVERED_FROM_EVIDENCE` | Historical representative response and verified checksum |
| `docs/evidence/validation-summary.md` | `RECOVERED_FROM_EVIDENCE` | Existing summarized final validation claims |
| Current validation evidence dated 2026-07-14 | `DIRECTLY_RECORDED` | Present lint, test, generation, OpenAPI, and diff-check results |
| `openapi/openapi.json` | `RECOVERED_FROM_EVIDENCE` | Current public contract snapshot |

## Global historical limitations

**Section confidence: HIGH**

- `[RECOVERED_FROM_GIT]` The branch reflog records checkout from `main` to the governed branch at `2026-07-14 00:46:01 -0600` from commit `5b99df1`.
- `[RECOVERED_FROM_GIT]` No modernization commit exists after `5b99df1`; Git therefore cannot allocate implementation work to CHG-specific commits.
- `[NOT_AVAILABLE]` Per-change implementation start and end timestamps are not recoverable.
- `[NOT_AVAILABLE]` The exact order of implementation commands and file edits is not recoverable.
- `[NOT_AVAILABLE]` Intermediate failures, retries, temporary hot-fixes, and their timing are not recoverable unless explicitly listed in an existing artifact.
- `[NOT_AVAILABLE]` Separate CHG-000 through CHG-011 commit hashes are not available.
- `[NOT_AVAILABLE]` A pre-change normalized OpenAPI snapshot is not available; this variance is directly recorded in the CHG-000 summary.
- `[RECOVERED_FROM_GIT]` The current branch and `main` both point to `5b99df1`; the original `main` commit pointer was not advanced by the uncommitted modernization.
- `[RECOVERED_FROM_GIT]` Local `main` is one commit ahead of and one commit behind `origin/main`.

---

## CHG-000 — Establish governed baseline and sandbox

### Governance basis

**Section confidence: HIGH**

- `[DIRECTLY_RECORDED]` Order: `0`; dependency: none.
- `[DIRECTLY_RECORDED]` The requested outcome was a reproducible baseline, dedicated branch, preservation/classification of existing changes, runtime/dependency validation, inventories, and baseline evidence.
- `[DIRECTLY_RECORDED]` The execution summary claims completion with a recorded OpenAPI variance.

### Pre-execution and branch state

**Section confidence: HIGH**

- `[RECOVERED_FROM_GIT]` The original local branch was `main` at `5b99df1794524f90d0ba109438d58f75cd8f1b2f`.
- `[RECOVERED_FROM_GIT]` The governed branch was created from that commit on 2026-07-14 according to reflog.
- `[RECOVERED_FROM_EVIDENCE]` Python `3.14.2` and `.venv/Scripts/python.exe` are recorded as the baseline runtime.
- `[RECOVERED_FROM_EVIDENCE]` Baseline validation recorded `41 passed` and 41/41 generated entities passing.
- `[DIRECTLY_RECORDED]` The baseline record classifies modified `README.md`, deleted `requirements`, five untracked governance documents, and `docs/evidence/CHG-003-workers-after.json` as pre-existing.
- `[NOT_AVAILABLE]` Independent immutable proof of the complete pre-existing untracked-file list at branch creation is not available outside the execution record.

### Execution and evidence

**Section confidence: MEDIUM**

- `[RECONSTRUCTED]` Current baseline evidence exists at `docs/evidence/CHG-000/baseline.md`.
- `[RECOVERED_FROM_GIT]` The working branch exists and remains checked out.
- `[NOT_AVAILABLE]` The exact command order used to establish the baseline is not preserved in repository artifacts.
- `[NOT_AVAILABLE]` Raw baseline pytest and validator logs were not persisted as immutable files.
- `[DIRECTLY_RECORDED]` The missing pre-change normalized OpenAPI snapshot is a Plan Variance.

### Acceptance, final state, and gate

**Section confidence: MEDIUM**

- `[RECONSTRUCTED]` Branch, runtime, dependency, entity, route-source, test, CI, and security inventories can be reproduced from the current repository and baseline note.
- `[NOT_AVAILABLE]` Exact representative baseline responses other than the CHG-003 workers evidence are not available.
- `[DIRECTLY_RECORDED]` Gate: open, with human review requested for the baseline variance.
- `[RECONSTRUCTED]` Actual final state: baseline and branch artifacts exist, but the baseline evidence set is not fully complete against the original expected evidence list.
- `[DIRECTLY_RECORDED]` Planned rollback was removal only of baseline artifacts; `[NOT_AVAILABLE]` no rollback execution was recorded.

---

## CHG-001 — Define common provider contract

### Governance basis and prior state

**Section confidence: HIGH**

- `[DIRECTLY_RECORDED]` Dependency: CHG-000.
- `[RECOVERED_FROM_GIT]` At base HEAD, `BaseProvider` exposed untyped `get_all` and `get_by_id` abstract methods.
- `[RECOVERED_FROM_GIT]` At base HEAD, provider construction and settings selection were implemented through the earlier factory/provider files without the current typed protocol module.

### Current implementation

**Section confidence: HIGH**

- `[RECONSTRUCTED]` `app/providers/contracts.py` defines typed collection/detail requests and results, provider capabilities, normalized provider errors, and a runtime-checkable protocol.
- `[RECONSTRUCTED]` `BaseProvider`, `MemoryProvider`, `DataverseProvider`, and `ProviderFactory` are aligned to the typed operations.
- `[RECONSTRUCTED]` Legacy `get_all` and `get_by_id` adapter methods remain on `BaseProvider` for compatibility.
- `[RECONSTRUCTED]` Provider selection is driven by the supplied settings object.
- `[INFERRED]` The compatibility methods were likely retained to reduce internal breakage; no explicit decision timestamp or rationale artifact proves this.

### Validation and acceptance

**Section confidence: HIGH for present state; LOW for history**

- `[RECONSTRUCTED]` Provider tests cover memory behavior, Dataverse URL/configuration behavior, and factory selection.
- `[DIRECTLY_RECORDED]` The current complete pytest run passes 60 tests.
- `[RECONSTRUCTED]` The provider modules contain no FastAPI imports.
- `[NOT_AVAILABLE]` A standalone historical provider-contract test log or static type-check result is not available.
- `[RECONSTRUCTED]` Actual final state satisfies the typed-contract and configuration-selection criteria in the current worktree.
- `[NOT_AVAILABLE]` Per-file implementation order, intermediate contract shapes, and temporary adapters are not recoverable.
- `[DIRECTLY_RECORDED]` Human validation is stated as not required in the execution supplement.

---

## CHG-002 — Introduce repository layer

### Governance basis and prior state

**Section confidence: HIGH**

- `[DIRECTLY_RECORDED]` Dependency: CHG-001.
- `[RECOVERED_FROM_GIT]` Base HEAD contains no `app/repositories` package.
- `[RECOVERED_FROM_GIT]` Base router implementations accessed providers or CSV/query utilities directly.

### Current implementation

**Section confidence: HIGH**

- `[RECONSTRUCTED]` `app/repositories/contracts.py` defines the repository protocol.
- `[RECONSTRUCTED]` `app/repositories/entity_repository.py` owns entity existence, metadata description, primary-key resolution, collection/detail provider calls, and provider-error translation.
- `[RECONSTRUCTED]` The active generated transport code does not import CSV loaders or concrete providers.
- `[RECONSTRUCTED]` `tests/unit/test_provider_repository_service.py` iterates all registered entities and verifies primary keys and repository collection results.

### Validation and acceptance

**Section confidence: HIGH for present state; LOW for execution sequence**

- `[DIRECTLY_RECORDED]` Current pytest and generated validation pass.
- `[DIRECTLY_RECORDED]` Current generated validation reports 41 entities with metadata, CSV, and primary-key checks passing.
- `[RECONSTRUCTED]` The repository package is framework-neutral and contains no FastAPI import.
- `[NOT_AVAILABLE]` Evidence that one controlled route was rewired before all routes is not available.
- `[NOT_AVAILABLE]` A preserved before/after repository response comparison is not available.
- `[RECONSTRUCTED]` Actual final state satisfies the current repository-boundary criteria.
- `[DIRECTLY_RECORDED]` Planned rollback was to revert route wiring while retaining the isolated repository; `[NOT_AVAILABLE]` no rollback execution was recorded.

---

## CHG-003 — Extract Entity Query Service

### Governance basis and prior state

**Section confidence: HIGH**

- `[DIRECTLY_RECORDED]` Dependency: CHG-002.
- `[RECOVERED_FROM_GIT]` Base HEAD dynamic routing constructed a provider and `QueryEngine`, retrieved metadata, ran queries, and assembled responses in the router.
- `[DIRECTLY_RECORDED]` The earlier source register marked CHG-003 `IMPLEMENTATION_INCOMPLETE`, `REVIEW_REQUIRED`, and awaiting human review because the earlier evidence did not prove repository and service boundaries.
- `[DIRECTLY_RECORDED]` Decision `DEC-CHG003-001` reopened CHG-003 for review; its approval state was `PENDING` in the source register.

### Current implementation

**Section confidence: HIGH**

- `[RECONSTRUCTED]` `app/services/entity_query_service.py` defines typed collection/detail inputs and results.
- `[RECONSTRUCTED]` The service coordinates repository access, query validation, filtering, ordering, pagination, selection, count calculation, and missing-record behavior.
- `[RECONSTRUCTED]` Domain/application errors are raised without FastAPI types.
- `[RECONSTRUCTED]` Active routers call the service through dependencies rather than constructing provider/query components.

### Evidence, acceptance, and unresolved history

**Section confidence: HIGH for current code; MEDIUM for prior evidence**

- `[RECOVERED_FROM_EVIDENCE]` The historical workers response exists and its SHA-256 matches the source register value `53604E...EEC48CF`.
- `[RECOVERED_FROM_EVIDENCE]` The source register records historical 41-test and generated-validator results at commit `5b99df1` on 2026-07-13.
- `[RECONSTRUCTED]` Current unit tests verify service count behavior, invalid filters, missing records, and absence of FastAPI imports.
- `[DIRECTLY_RECORDED]` Current pytest passes 60 tests.
- `[NOT_AVAILABLE]` A human approval closing `DEC-CHG003-001` was not found.
- `[NOT_AVAILABLE]` Timing of the transition from the earlier incomplete state to the current implementation is not recoverable.
- `[RECONSTRUCTED]` Actual technical final state now contains the required service and repository boundaries.
- `[INFERRED]` The execution supplement's `Passed` status appears to be an AI technical conclusion, not evidence of the previously required human approval.

---

## CHG-004 — Implement dependency injection

### Governance basis and prior state

**Section confidence: HIGH**

- `[DIRECTLY_RECORDED]` Dependency: approved CHG-003 completion.
- `[RECOVERED_FROM_GIT]` Base HEAD used module globals and router-time construction for metadata, providers, queries, and security services.
- `[DIRECTLY_RECORDED]` The earlier source register marked CHG-004 blocked by CHG-003 and required review.

### Current implementation

**Section confidence: HIGH**

- `[RECONSTRUCTED]` `app/core/container.py` constructs settings, loader, registry, provider, repository, query service, authentication, and authorization per application.
- `[RECONSTRUCTED]` `app/api/dependencies.py` resolves these objects from `request.app.state.container`.
- `[RECONSTRUCTED]` FastAPI `Depends` appears at API/security transport boundaries; repository and entity-query-service modules remain framework-neutral.
- `[RECOVERED_FROM_GIT]` The old global `app/core/services.py` is deleted in the current tracked diff.

### Validation, gate, and final state

**Section confidence: HIGH for present state; MEDIUM for governance closure**

- `[RECONSTRUCTED]` `tests/integration/test_app_factory.py` verifies separate containers, registries, dependency overrides, settings, and memory-provider import behavior.
- `[DIRECTLY_RECORDED]` Current pytest passes.
- `[NOT_AVAILABLE]` A separate dependency graph artifact or import trace log is not available.
- `[NOT_AVAILABLE]` Human approval unblocking CHG-004 after the prior CHG-003 gate was not found.
- `[RECONSTRUCTED]` Actual technical final state provides explicit, replaceable dependencies and isolated app contexts.
- `[DIRECTLY_RECORDED]` The later execution supplement states human validation is not required; this conflicts with the earlier blocked/review state and does not itself prove the missing approval event.

---

## CHG-005 — Separate API schemas and internal models

### Governance basis and prior state

**Section confidence: HIGH**

- `[DIRECTLY_RECORDED]` Dependencies: CHG-004, coordinated with CHG-009.
- `[RECOVERED_FROM_GIT]` Base HEAD placed public response models under `app/models` and generated Pydantic classes under `app/models/generated`.

### Current implementation

**Section confidence: HIGH**

- `[RECONSTRUCTED]` `app/schemas/entities.py` defines public collection, detail, and query metadata schemas.
- `[RECONSTRUCTED]` `app/schemas/errors.py` defines the public error envelope.
- `[RECONSTRUCTED]` Compatibility re-exports remain under `app/models`.
- `[RECONSTRUCTED]` Canonical routes declare collection/detail response models and documented error models.
- `[RECOVERED_FROM_EVIDENCE]` `openapi/openapi.json` represents the current generated contract and has SHA-256 `BD128D...EB0E1`.

### Validation, variance, and final state

**Section confidence: HIGH for current state; LOW for compatibility history**

- `[DIRECTLY_RECORDED]` OpenAPI freshness and current pytest pass.
- `[RECONSTRUCTED]` Contract tests verify nullable `total_count`, error schema presence, bearer security, and removal of default 422 declarations.
- `[NOT_AVAILABLE]` A normalized pre-change OpenAPI snapshot and semantic before/after diff are not available.
- `[NOT_AVAILABLE]` Formal human approval of all public schema changes was not found.
- `[RECONSTRUCTED]` Actual final state separates the implemented public envelope schemas, while generated entity-detail models remain in the legacy generated-model location.
- `[INFERRED]` Compatibility re-exports likely reduce import breakage, but explicit rationale timing is not recorded.

---

## CHG-006 — Establish canonical route surface

### Governance basis and decision history

**Section confidence: HIGH**

- `[DIRECTLY_RECORDED]` Dependencies: CHG-003, CHG-004, and an approved route compatibility decision.
- `[RECOVERED_FROM_GIT]` Base HEAD mounted active `/entities` routes while generated `/api/v1/{entity}` modules existed but were not registered as the canonical surface.
- `[DIRECTLY_RECORDED]` Decision `DCD-0002` deferred canonical route selection and prohibited deletion/deprecation before human approval; its state was `PENDING_REVIEW`.
- `[NOT_AVAILABLE]` A later human approval selecting `/api/v1/{entity}` was not found.

### Current implementation

**Section confidence: HIGH**

- `[RECONSTRUCTED]` `app/main.py` registers `/api/v1/{entity}` as the OpenAPI-visible entity surface for all registry entities.
- `[RECONSTRUCTED]` `/entities/{entity}` is still registered using the same service path, marked legacy/deprecated internally, and hidden from canonical OpenAPI.
- `[RECONSTRUCTED]` Generated router files expose transport-only `build_router(registry)` factories.
- `[RECONSTRUCTED]` The runtime generator contains transport declarations and delegates orchestration to dependencies and the query service.

### Validation, compatibility, and gate

**Section confidence: HIGH for current route state; LOW for authorization history**

- `[RECONSTRUCTED]` Contract tests cover all metadata entity collection/detail paths, unique operation IDs, and canonical/legacy response equivalence.
- `[DIRECTLY_RECORDED]` Current pytest, generated validation, and OpenAPI freshness pass.
- `[RECOVERED_FROM_EVIDENCE]` Canonical paths are present in the current OpenAPI snapshot; hidden legacy paths are absent from it.
- `[DIRECTLY_RECORDED]` The execution supplement states the legacy removal date is unapproved and the compatibility gate remains open.
- `[NOT_AVAILABLE]` The required human approval to declare `/api/v1` canonical is not available.
- `[RECONSTRUCTED]` Actual technical final state has one OpenAPI-visible canonical surface plus a compatibility surface.
- `[INFERRED]` Retaining the legacy path appears intended to mitigate the missing removal approval; no dated decision proves this rationale.

---

## CHG-007 — Standardize error handling

### Governance basis and prior state

**Section confidence: HIGH**

- `[DIRECTLY_RECORDED]` Dependencies: CHG-003 and CHG-006.
- `[RECOVERED_FROM_GIT]` Base HEAD used ad hoc `HTTPException` handling, exposed `str(exc)` for unexpected errors, and returned an HTTP-success detail envelope for a missing record.

### Current implementation

**Section confidence: HIGH**

- `[RECONSTRUCTED]` `app/core/errors.py` defines framework-neutral application errors with stable codes and status mappings.
- `[RECONSTRUCTED]` `app/core/exceptions.py` centrally translates application, request-validation, HTTP, and unexpected errors.
- `[RECONSTRUCTED]` Unexpected errors return a fixed sanitized message rather than `str(exc)`.
- `[RECONSTRUCTED]` `app/core/middleware.py` assigns or propagates a request ID and returns it in `X-Request-ID`.
- `[RECONSTRUCTED]` Error responses use the schema in `app/schemas/errors.py`.

### Validation and final state

**Section confidence: HIGH for covered cases; MEDIUM overall**

- `[RECONSTRUCTED]` Contract tests verify missing-record 404, request ID, and malformed-query 400 behavior.
- `[RECONSTRUCTED]` Security tests exercise 401 and 403 responses.
- `[DIRECTLY_RECORDED]` Current pytest passes.
- `[NOT_AVAILABLE]` A persisted 500/provider-failure response sample and log-safety audit artifact are not available.
- `[NOT_AVAILABLE]` A complete historical error-status matrix with execution timestamps is not available.
- `[RECONSTRUCTED]` Actual final state implements the central envelope and mappings, with some expected evidence represented only by code/tests rather than raw samples.

---

## CHG-008 — Strengthen authentication and authorization

### Governance basis and approval

**Section confidence: HIGH**

- `[DIRECTLY_RECORDED]` Dependencies: CHG-004, CHG-006, configuration, and the approved prototype security decision.
- `[DIRECTLY_RECORDED]` `DCD-0001` approved the prototype design with conditions and prohibited production fallback to `X-Department`.
- `[DIRECTLY_RECORDED]` Production approval remained pending in the source register.

### Current implementation

**Section confidence: HIGH**

- `[RECONSTRUCTED]` `app/security/authentication.py` validates JWT signature, algorithm, issuer, audience, expiry, issued-at time, tenant claim, and caller identity.
- `[RECONSTRUCTED]` Delegated scopes and application roles are normalized into `UserContext`.
- `[RECONSTRUCTED]` `app/security/authorization.py` applies centralized default-deny entity policy, department checks for delegated callers, app-role checks, safe audit logging, and field omission.
- `[RECONSTRUCTED]` `app/security/security_dependencies.py` never falls back to the demo header after bearer credentials are presented.
- `[RECONSTRUCTED]` `Settings.demo_mode_active` disables header demo mode in production.
- `[RECONSTRUCTED]` `.env.example`, `requirements.txt`, and `pyproject.toml` declare relevant configuration and JWT/test dependencies.

### Validation, gate, and final state

**Section confidence: HIGH for local prototype; LOW for production readiness**

- `[RECONSTRUCTED]` Security tests use locally generated RSA keys for valid delegated tokens, missing department mapping, app roles, invalid-token no-fallback, production demo rejection, and sensitive-field permission behavior.
- `[DIRECTLY_RECORDED]` Current pytest passes.
- `[NOT_AVAILABLE]` Real Entra tenant tokens, live JWKS behavior, tenant app registration, production roles/scopes, and directory mapping evidence are not available.
- `[NOT_AVAILABLE]` A human production security approval is not available.
- `[DIRECTLY_RECORDED]` The execution supplement keeps production activation blocked pending tenant configuration and security review.
- `[RECONSTRUCTED]` Actual final state implements the locally testable prototype security design, not proven production activation.
- `[DIRECTLY_RECORDED]` Planned rollback prohibits invalid-token fallback; `[NOT_AVAILABLE]` no rollback execution was recorded.

---

## CHG-009 — Define collection count contract

### Governance basis and contract source

**Section confidence: HIGH**

- `[DIRECTLY_RECORDED]` Dependencies: CHG-003 and public contract review.
- `[DIRECTLY_RECORDED]` `docs/API_Contract_and_Compatibility_Policy_EN.md` states that `count` is current-page size and `total_count` is the filtered pre-pagination total only when requested.
- `[RECOVERED_FROM_GIT]` Base `QueryEngine` calculated total before paging but the active router populated `total_count` without conditioning it on `$count`.

### Current implementation

**Section confidence: HIGH**

- `[RECONSTRUCTED]` `QueryEngine` applies filtering, ordering, total calculation, paging, and selection in that order.
- `[RECONSTRUCTED]` `EntityQueryService` returns `total_count` only when `include_total_count` is true.
- `[RECONSTRUCTED]` Collection schemas declare `total_count` nullable.
- `[RECONSTRUCTED]` Canonical and compatibility routes use the same service semantics.

### Validation, approval, and final state

**Section confidence: HIGH for behavior; MEDIUM for approval provenance**

- `[RECONSTRUCTED]` Unit and smoke tests verify page count and null/non-null total-count behavior.
- `[RECONSTRUCTED]` OpenAPI contract tests verify nullability.
- `[DIRECTLY_RECORDED]` Current pytest and OpenAPI freshness pass.
- `[NOT_AVAILABLE]` A discrete human approval record for the count-contract change was not found.
- `[DIRECTLY_RECORDED]` The execution supplement treats the contract policy wording as the governing semantics.
- `[RECONSTRUCTED]` Actual final state consistently implements the documented semantics.
- `[NOT_AVAILABLE]` A provider-by-provider raw response matrix is not available.

---

## CHG-010 — Establish layered test strategy and CI

### Governance basis and prior state

**Section confidence: HIGH**

- `[DIRECTLY_RECORDED]` Dependency: CHG-000, with progressive expansion.
- `[RECOVERED_FROM_GIT]` Base CI installed the application, generated artifacts, started Uvicorn, and smoke-tested the root endpoint; it did not run the current layered gates.
- `[RECOVERED_FROM_EVIDENCE]` Baseline pytest recorded 41 passing tests.

### Current implementation

**Section confidence: HIGH**

- `[RECONSTRUCTED]` Tests are present under unit, contract, security, integration, existing component-test, and smoke locations.
- `[RECONSTRUCTED]` `pyproject.toml` declares test extras and `requirements.txt` replaces the invalid `httpx2` entry with `httpx` and adds JWT crypto support.
- `[RECONSTRUCTED]` `.github/workflows/build.yml` gates Ruff, pytest, generated validation, OpenAPI freshness, and application-factory import.
- `[RECONSTRUCTED]` `scripts/export_openapi.py` generates/checks the normalized snapshot.
- `[RECONSTRUCTED]` `scripts/validate_generated_api.py` validates generated router factories.

### Validation, CI status, and final state

**Section confidence: HIGH for local execution; LOW for hosted CI**

- `[DIRECTLY_RECORDED]` Current validation reports Ruff passed, 60 tests passed, 41 entities passed generated validation, OpenAPI current, and `git diff --check` successful.
- `[RECOVERED_FROM_EVIDENCE]` The current validation results are recorded in `docs/evidence/CHG-000-011_Current_Validation_2026-07-14.md`.
- `[NOT_AVAILABLE]` A GitHub Actions run for the uncommitted modernization is not available.
- `[NOT_AVAILABLE]` Coverage percentage/report, live Dataverse integration result, and performance result are not available.
- `[RECONSTRUCTED]` Actual final state establishes local layered validation and a CI definition, while hosted-CI execution remains unproven.
- `[DIRECTLY_RECORDED]` The execution supplement requests review of CI results after push.

---

## CHG-011 — Introduce application factory

### Governance basis and prior state

**Section confidence: HIGH**

- `[DIRECTLY_RECORDED]` Dependencies: CHG-004 and canonical routes from CHG-006.
- `[RECOVERED_FROM_GIT]` Base `app/main.py` constructed the FastAPI instance and registered middleware, exceptions, and routes directly during module import.

### Current implementation

**Section confidence: HIGH**

- `[RECONSTRUCTED]` `app/main.py` defines `create_app(settings=None, dependency_overrides=None)`.
- `[RECONSTRUCTED]` The factory builds a per-application container and registers middleware, exception handlers, system, metadata, AI, canonical, compatibility, root, and governed OpenAPI behavior.
- `[RECONSTRUCTED]` `app = create_app()` remains available for Uvicorn startup.
- `[RECONSTRUCTED]` System, metadata, and AI routers obtain application-scoped dependencies instead of importing the deleted global core service container.

### Validation and final state

**Section confidence: HIGH for tested isolation; MEDIUM for lifecycle completeness**

- `[RECONSTRUCTED]` Integration tests verify separate containers/registries/settings and non-leaking dependency overrides.
- `[DIRECTLY_RECORDED]` Current pytest, import validation, generated validation, and OpenAPI freshness pass.
- `[RECONSTRUCTED]` Provider construction does not initiate a Dataverse network call during app import; Dataverse operation connections are deferred.
- `[NOT_AVAILABLE]` A persisted Uvicorn startup/shutdown log is not available.
- `[NOT_AVAILABLE]` Explicit lifecycle-hook behavior is not evidenced because no governed startup/shutdown hooks are present in the current factory.
- `[RECONSTRUCTED]` Actual final state provides isolated app construction and the standard entry point, with lifecycle-hook evidence not applicable to implemented hooks but not fully matching the original requested evidence list.

---

## Cross-change decision, approval, and dependency reconciliation

**Section confidence: HIGH**

- `[DIRECTLY_RECORDED]` Prototype security approval exists as `DCD-0001`; production approval does not.
- `[DIRECTLY_RECORDED]` Route decision `DCD-0002` remained pending in the source register.
- `[DIRECTLY_RECORDED]` CHG-003 review decision `DEC-CHG003-001` and human review `HR-0001` remained pending in the source register.
- `[NOT_AVAILABLE]` Later artifacts proving closure of `DCD-0002`, `DEC-CHG003-001`, or `HR-0001` were not found.
- `[RECONSTRUCTED]` The technical dependencies CHG-001→CHG-004 and CHG-011 are present in the current implementation.
- `[INFERRED]` The current implementation was executed as one intertwined working-tree modernization rather than auditable CHG-specific commits; Git cannot prove a stricter sequence.
- `[NOT_AVAILABLE]` Human authorization timing for public route, error, schema, count, or security changes cannot be recovered beyond the recorded prototype security decision.

## Overall conclusion

**Section confidence: HIGH for current technical state; MEDIUM-LOW for historical execution and governance closure**

- `[DIRECTLY_RECORDED]` Current local validations all pass at the dirty working-tree state documented in the current validation evidence.
- `[RECONSTRUCTED]` The current code materially implements the technical objectives of CHG-001 through CHG-011 and most CHG-000 baseline objectives.
- `[RECOVERED_FROM_GIT]` None of the modernization changes is contained in a new commit, so the implementation is not commit-pinned or separable by Change ID.
- `[NOT_AVAILABLE]` Exact command chronology, intermediate failures, temporary fixes, per-change dates, per-change commits, and several human approvals are unavailable.
- `[DIRECTLY_RECORDED]` Production Entra activation remains gated.
- `[DIRECTLY_RECORDED]` Legacy-route sunset remains gated.
- `[RECONSTRUCTED]` Technical “passed” status should not be interpreted as proof that missing human gates were satisfied.
