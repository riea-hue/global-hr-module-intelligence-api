import re
from typing import Any


_FILTER_PATTERN = re.compile(
    r"^\s*([A-Za-z_][A-Za-z0-9_]*)\s+(eq|ne)\s+'([^']*)'\s*$",
    re.IGNORECASE,
)


def _parse_filter(filter_expression: str) -> tuple[str, str, str] | None:
    match = _FILTER_PATTERN.match(filter_expression)
    if not match:
        return None

    field, operator, value = match.groups()
    return field, operator.lower(), value


def apply_filter(
    rows: list[dict[str, Any]],
    filter_expression: str | None,
) -> list[dict[str, Any]]:
    if not filter_expression:
        return [dict(row) for row in rows]

    parsed_filter = _parse_filter(filter_expression)
    if not parsed_filter:
        return [dict(row) for row in rows]

    field, operator, value = parsed_filter

    if operator == "eq":
        return [dict(row) for row in rows if row.get(field) == value]

    if operator == "ne":
        return [dict(row) for row in rows if row.get(field) != value]

    return [dict(row) for row in rows]
