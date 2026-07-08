import re
from typing import Any


_ORDERBY_PATTERN = re.compile(
    r"^\s*([A-Za-z_][A-Za-z0-9_]*)(?:\s+(asc|desc))?\s*$",
    re.IGNORECASE,
)


def _parse_orderby(orderby: str) -> tuple[str, str] | None:
    match = _ORDERBY_PATTERN.match(orderby)
    if not match:
        return None

    field, direction = match.groups()
    return field, (direction or "asc").lower()


def _sort_key(row: dict[str, Any], field: str) -> tuple[bool, str]:
    value = row.get(field)
    return value is None, str(value)


def apply_orderby(
    rows: list[dict[str, Any]],
    orderby: str | None,
) -> list[dict[str, Any]]:
    if not orderby:
        return [dict(row) for row in rows]

    parsed_orderby = _parse_orderby(orderby)
    if not parsed_orderby:
        return [dict(row) for row in rows]

    field, direction = parsed_orderby
    if not any(field in row for row in rows):
        return [dict(row) for row in rows]

    reverse = direction == "desc"
    return sorted(
        [dict(row) for row in rows],
        key=lambda row: _sort_key(row, field),
        reverse=reverse,
    )
