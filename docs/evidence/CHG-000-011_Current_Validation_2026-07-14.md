# CHG-000–011 Current Validation Evidence

- `[DIRECTLY_RECORDED]` Validation date: `2026-07-14`.
- `[RECOVERED_FROM_GIT]` Branch: `feature/CHG-000-011-governed-modernization`.
- `[RECOVERED_FROM_GIT]` Base HEAD: `5b99df1794524f90d0ba109438d58f75cd8f1b2f`.
- `[RECOVERED_FROM_GIT]` The modernization is present in a dirty, uncommitted worktree.
- `[RECOVERED_FROM_GIT]` Git hash-object value for the tracked binary diff: `d8ae52528a54e652b9716bc2689d39a361ed22e9`.
- `[DIRECTLY_RECORDED]` `python -m ruff check app tests engine scripts`: `All checks passed!`.
- `[DIRECTLY_RECORDED]` `python -m pytest -q`: `60 passed in 21.64s`.
- `[DIRECTLY_RECORDED]` `python scripts/validate_generated_api.py`: application import and all 41 entities passed.
- `[DIRECTLY_RECORDED]` `python scripts/export_openapi.py --check`: `OpenAPI snapshot is current.`
- `[DIRECTLY_RECORDED]` `git diff --check`: exit code `0`; line-ending warnings were emitted but no whitespace error was reported.
- `[RECOVERED_FROM_EVIDENCE]` `docs/evidence/CHG-003-workers-after.json` SHA-256: `53604DEDB682399236EC9C74216C00B8EBF4A5CC5D7671738483091DAEEC48CF`.
- `[RECOVERED_FROM_EVIDENCE]` `openapi/openapi.json` SHA-256: `BD128DCAAE27FCC3A9A375A19467AF3B25FC8CFB56239F5A1DC7B5C1129EB0E1`.
- `[NOT_AVAILABLE]` A commit hash containing the current modernization is not available because the changes are uncommitted.
- `[NOT_AVAILABLE]` The tracked-diff hash does not identify the content of untracked files and is not a complete source-tree hash.
