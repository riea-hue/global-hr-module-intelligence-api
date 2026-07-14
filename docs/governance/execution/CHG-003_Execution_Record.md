# CHG-003 Execution Record

`EntityQueryService` owns collection/detail coordination, query validation,
filter/order/page/select orchestration, count calculation, and internal results.
Its module contains no FastAPI import. Isolated service and regression tests pass.
