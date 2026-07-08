from typing import Any

from app.query.filter_engine import apply_filter
from app.query.orderby_engine import apply_orderby
from app.query.paging_engine import apply_paging
from app.query.query_params import QueryParams, QueryResult
from app.query.select_engine import apply_select


class QueryEngine:
    def execute(
        self,
        rows: list[dict[str, Any]],
        query: QueryParams,
    ) -> QueryResult:
        filtered_rows = apply_filter(rows, query.filter)
        ordered_rows = apply_orderby(filtered_rows, query.orderby)
        total_count = len(ordered_rows)
        paged_rows = apply_paging(ordered_rows, query.top, query.skip)
        selected_rows = apply_select(paged_rows, query.select)

        return QueryResult(
            rows=selected_rows,
            count=len(selected_rows),
            total_count=total_count,
            query=query,
        )
