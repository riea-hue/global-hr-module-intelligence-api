from app.query.query_engine import QueryEngine
from app.query.query_params import QueryParams


SAMPLE_ROWS = [
    {
        "worker_id": "W0002",
        "employee_id": "100002",
        "first_name": "Ana",
        "last_name": "Lopez",
        "worker_status": "Inactive",
    },
    {
        "worker_id": "W0001",
        "employee_id": "100001",
        "first_name": "Pablo",
        "last_name": "Martinez",
        "worker_status": "Active",
    },
    {
        "worker_id": "W0003",
        "employee_id": "100003",
        "first_name": "Carlos",
        "last_name": "Ruiz",
        "worker_status": "Active",
    },
]


def test_select_returns_only_selected_fields():
    engine = QueryEngine()

    result = engine.execute(
        SAMPLE_ROWS,
        QueryParams(select="worker_id,first_name"),
    )

    assert result.count == 3
    assert result.rows[0] == {"worker_id": "W0002", "first_name": "Ana"}
    assert set(result.rows[1].keys()) == {"worker_id", "first_name"}


def test_top_limits_rows():
    engine = QueryEngine()

    result = engine.execute(SAMPLE_ROWS, QueryParams(top=1))

    assert result.count == 1
    assert len(result.rows) == 1
    assert result.rows[0]["worker_id"] == "W0002"


def test_skip_skips_rows():
    engine = QueryEngine()

    result = engine.execute(SAMPLE_ROWS, QueryParams(skip=1))

    assert result.count == 2
    assert [row["worker_id"] for row in result.rows] == ["W0001", "W0003"]


def test_filter_eq_returns_active_workers():
    engine = QueryEngine()

    result = engine.execute(
        SAMPLE_ROWS,
        QueryParams(filter="worker_status eq 'Active'"),
    )

    assert result.count == 2
    assert [row["worker_id"] for row in result.rows] == ["W0001", "W0003"]


def test_filter_ne_excludes_inactive_workers():
    engine = QueryEngine()

    result = engine.execute(
        SAMPLE_ROWS,
        QueryParams(filter="worker_status ne 'Inactive'"),
    )

    assert result.count == 2
    assert [row["worker_id"] for row in result.rows] == ["W0001", "W0003"]


def test_orderby_first_name_asc_sorts_correctly():
    engine = QueryEngine()

    result = engine.execute(SAMPLE_ROWS, QueryParams(orderby="first_name asc"))

    assert [row["first_name"] for row in result.rows] == ["Ana", "Carlos", "Pablo"]


def test_orderby_first_name_desc_sorts_correctly():
    engine = QueryEngine()

    result = engine.execute(SAMPLE_ROWS, QueryParams(orderby="first_name desc"))

    assert [row["first_name"] for row in result.rows] == ["Pablo", "Carlos", "Ana"]


def test_unknown_selected_fields_are_ignored():
    engine = QueryEngine()

    result = engine.execute(
        SAMPLE_ROWS,
        QueryParams(select="worker_id,missing_field"),
    )

    assert result.rows[0] == {"worker_id": "W0002"}


def test_unsupported_filter_syntax_returns_unfiltered_data():
    engine = QueryEngine()

    result = engine.execute(
        SAMPLE_ROWS,
        QueryParams(filter="worker_status contains 'Active'"),
    )

    assert [row["worker_id"] for row in result.rows] == [
        "W0002",
        "W0001",
        "W0003",
    ]


def test_total_count_returns_count_before_paging():
    engine = QueryEngine()

    result = engine.execute(
        SAMPLE_ROWS,
        QueryParams(top=1),
    )

    assert result.count == 1
    assert result.total_count == 3
