from typing import Any


def apply_paging(
    rows: list[dict[str, Any]],
    top: int | None,
    skip: int | None,
) -> list[dict[str, Any]]:
    start = max(skip or 0, 0)
    paged_rows = [dict(row) for row in rows[start:]]

    if top is None:
        return paged_rows

    limit = max(top, 0)
    return paged_rows[:limit]
