# CHG-006 Execution Record

The canonical surface is `/api/v1/{entity}` for all 41 entities. The prior
`/entities/{entity}` surface uses the same service and dependencies, is hidden from
canonical OpenAPI, and remains as a compatibility path. Generated router artifacts are
transport-only factories and are not registered independently. No duplicate operation
IDs exist. A sunset date requires human approval before legacy removal.
