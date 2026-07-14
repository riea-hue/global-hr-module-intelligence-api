# CHG-011 Execution Record

`create_app()` explicitly creates the container, middleware, exception handlers,
system/metadata/AI routes, canonical routes, and compatibility routes. Standard
`app = create_app()` startup remains. Separate app instances have separate registries,
repositories, services, security policies, and dependency overrides.
