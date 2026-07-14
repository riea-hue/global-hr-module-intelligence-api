# CHG-009 Execution Record

Filtering precedes total calculation, ordering follows filtering, paging follows total
calculation, and selection does not alter counts. `count` is returned page size.
`total_count` is null unless `$count=true`, when it is the filtered pre-pagination
total. Service, schema, API, OpenAPI, and contract tests agree.
