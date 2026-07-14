# CHG-000 Baseline Evidence

- Repository: `global-hr-module-intelligence-api`
- Local path: `C:\Users\Pablo Martinez\RIEA_DEV\global-hr-module-intelligence-api`
- Original branch/commit: `main` / `5b99df1794524f90d0ba109438d58f75cd8f1b2f`
- Remote main: `62f683269d458195966f6903619f160cc2897320`
- Working branch: `feature/CHG-000-011-governed-modernization`
- Python: `3.14.2`
- Baseline pytest: `41 passed in 1.71s`
- Generated API: application import plus 41 entities passed
- Dependency variance: `httpx2` was declared but `httpx` was absent
- Baseline active entity surface: metadata-generated `/entities/{entity}` collection
  and detail routes; generated `/api/v1/{entity}` modules existed but were not active
- Known behavior: missing detail returned HTTP 200 failure body; `total_count` was
  always populated; `X-Department` was accepted as caller identity in development

Pre-existing worktree changes are listed in the CHG-000 execution record and were
preserved.
