# CHG-004 Execution Record

`ApplicationContainer` constructs settings, metadata, provider, repository, service,
authentication, and authorization per application. FastAPI dependencies resolve from
`request.app.state`; routers no longer construct concrete resources. Isolation and
override-leak tests pass.
