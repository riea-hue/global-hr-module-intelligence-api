from typing import Any


def apply_select(
    rows: list[dict[str, Any]], select: str | None
) -> list[dict[str, Any]]:
    if not select:
        return [dict(row) for row in rows]

    columns = [column.strip() for column in select.split(",") if column.strip()]
    if not columns:
        return [dict(row) for row in rows]

    selected_rows: list[dict[str, Any]] = []
    for row in rows:
        selected_rows.append(
            {column: row[column] for column in columns if column in row}
        )

    return selected_rows
