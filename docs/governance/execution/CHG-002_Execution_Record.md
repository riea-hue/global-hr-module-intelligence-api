# CHG-002 Execution Record

`app/repositories` now owns entity existence, metadata description, primary-key
resolution, provider calls, and provider-error translation. Entity coverage validates
all 41 metadata entities and their keys without transport dependencies.
