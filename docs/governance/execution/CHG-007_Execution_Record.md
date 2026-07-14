# CHG-007 Execution Record

Application errors are framework-neutral and centrally translated. Invalid queries
use 400, missing records use 404, authentication uses 401, authorization uses 403,
provider failures use 502, and unexpected failures use a sanitized 500. Every envelope
contains a stable code and request ID; raw exceptions and paths are not exposed.
