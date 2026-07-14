# CHG-000 Execution Record

## Baseline

- Original branch: `main`
- Original commit: `5b99df1794524f90d0ba109438d58f75cd8f1b2f`
- Remote `origin/main`: `62f683269d458195966f6903619f160cc2897320`
- Divergence: one local-only and one remote-only commit
- Working branch: `feature/CHG-000-011-governed-modernization`
- Runtime: Python `3.14.2` at `.venv/Scripts/python.exe`
- Baseline tests: `41 passed`
- Baseline generated API validation: `41/41` entities passed

Pre-existing changes were `README.md` (modified), `requirements` (deleted), five
untracked governance documents, and `docs/evidence/CHG-003-workers-after.json`.
They remain excluded from Codex attribution.

## Plan Variance

The normalized pre-change OpenAPI file was not persisted before application changes
began. The baseline route implementation and behavior were inspected, baseline tests
were captured, and the final normalized snapshot is governed, but the missing raw
pre-change snapshot cannot be recreated without falsifying execution timing.

## Acceptance and Evidence

Branch, runtime, dependencies, route sources, entities, providers, tests, CI, and
security configuration were inventoried. See `docs/evidence/CHG-000/baseline.md`.
