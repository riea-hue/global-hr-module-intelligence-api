import time
import requests

BASE_URL = "http://127.0.0.1:8000"

ALLOWED_DEPARTMENT = "HR Data Governance"
DENIED_DEPARTMENT = "Payroll"

ALLOWED_HEADERS = {"X-Department": ALLOWED_DEPARTMENT}

MAX_RESPONSE_MS = 2000

KNOWN_ENTITIES = [
    "workers",
    "absence_plans",
    "applications",
]


def assert_status(response, expected_status, test_name):
    if response.status_code != expected_status:
        raise AssertionError(
            f"{test_name} failed | Expected {expected_status}, "
            f"got {response.status_code} | {response.text}"
        )


def assert_response_time(start_time, max_ms, test_name):
    elapsed_ms = (time.time() - start_time) * 1000
    if elapsed_ms > max_ms:
        raise AssertionError(
            f"{test_name} failed | Response time {elapsed_ms:.2f}ms exceeded {max_ms}ms"
        )


def get_entity_collection(entity, headers=None, params=None):
    return requests.get(
        f"{BASE_URL}/entities/{entity}",
        headers=headers or {},
        params=params or {},
    )


def test_health():
    start = time.time()
    response = requests.get(f"{BASE_URL}/health")
    assert_status(response, 200, "Health check")
    assert_response_time(start, 1000, "Health check")


def test_missing_department_header():
    response = get_entity_collection(
        "absence_plans",
        params={"$top": 1},
    )

    data = response.json()

    if response.status_code == 200 and data.get("success") is not False:
        raise AssertionError(
            f"Missing department header failed | Expected access error, got {response.text}"
        )

    if data.get("error") != "Missing required header: X-Department":
        raise AssertionError(f"Unexpected missing header error | {response.text}")


def test_allowed_access():
    response = get_entity_collection(
        "absence_plans",
        headers={"X-Department": "HR Data Governance"},
        params={"$top": 3, "$count": "true"},
    )

    assert_status(response, 200, "Allowed RBAC access")

    data = response.json()

    if data.get("success") is not True:
        raise AssertionError(f"Allowed access returned unsuccessful payload | {data}")

    if data.get("count") != 3:
        raise AssertionError(f"Expected count 3, got {data.get('count')} | {data}")

    if data.get("total_count") != 3:
        raise AssertionError(
            f"Expected total_count 3, got {data.get('total_count')} | {data}"
        )


def test_denied_access():
    response = get_entity_collection(
        "applications",
        headers={"X-Department": "Payroll"},
        params={"$top": 1},
    )

    data = response.json()

    if response.status_code == 200 and data.get("success") is not False:
        raise AssertionError(
            f"Denied RBAC access failed | Expected access error, got {response.text}"
        )

    if data.get("error") != "Access denied.":
        raise AssertionError(f"Unexpected denied access error | {response.text}")


def test_odata_select():
    response = get_entity_collection(
        "absence_plans",
        headers={"X-Department": "HR Data Governance"},
        params={
            "$select": "absence_plan_id,absence_plan_name,country",
            "$top": 2,
        },
    )

    assert_status(response, 200, "OData select")

    data = response.json()
    rows = data.get("data", [])

    if len(rows) != 2:
        raise AssertionError(f"Expected 2 rows, got {len(rows)} | {data}")

    expected_columns = {"absence_plan_id", "absence_plan_name", "country"}

    for row in rows:
        if set(row.keys()) != expected_columns:
            raise AssertionError(
                f"OData select returned unexpected columns | "
                f"Expected {expected_columns}, got {set(row.keys())}"
            )


def test_odata_filter():
    response = get_entity_collection(
        "absence_plans",
        headers={"X-Department": "HR Data Governance"},
        params={
            "$filter": "country eq 'Australia'",
            "$count": "true",
        },
    )

    assert_status(response, 200, "OData filter")

    data = response.json()
    rows = data.get("data", [])

    if not rows:
        raise AssertionError(f"Expected filtered rows, got empty data | {data}")

    for row in rows:
        if row.get("country") != "Australia":
            raise AssertionError(f"Filter failed | Unexpected row: {row}")


def test_odata_orderby_desc():
    response = get_entity_collection(
        "absence_plans",
        headers={"X-Department": "HR Data Governance"},
        params={
            "$orderby": "absence_plan_id desc",
            "$top": 3,
        },
    )

    assert_status(response, 200, "OData orderby desc")

    data = response.json()
    rows = data.get("data", [])
    ids = [row["absence_plan_id"] for row in rows]

    if ids != sorted(ids, reverse=True):
        raise AssertionError(f"Orderby desc failed | IDs: {ids}")


def test_odata_skip_top():
    response = get_entity_collection(
        "absence_plans",
        headers={"X-Department": "HR Data Governance"},
        params={
            "$skip": 1,
            "$top": 2,
            "$count": "true",
        },
    )

    assert_status(response, 200, "OData skip/top")

    data = response.json()
    rows = data.get("data", [])

    if len(rows) != 2:
        raise AssertionError(
            f"Expected 2 rows after skip/top, got {len(rows)} | {data}"
        )

    if rows[0].get("absence_plan_id") != "AP00002":
        raise AssertionError(f"Expected first row AP00002 after skip, got {rows[0]}")


def test_cross_domain_applications():
    response = get_entity_collection(
        "applications",
        headers={"X-Department": "Talent Acquisition"},
        params={
            "$select": "application_id,application_status,application_stage",
            "$top": 2,
            "$count": "true",
        },
    )

    assert_status(response, 200, "Applications cross-domain test")

    data = response.json()

    if data.get("success") is not True:
        raise AssertionError(f"Applications test failed | {data}")

    if data.get("entity") != "applications":
        raise AssertionError(f"Expected applications entity, got {data.get('entity')}")

    if data.get("count") != 2:
        raise AssertionError(f"Expected count 2, got {data.get('count')}")


def run_all():
    print("Global HR Intelligence API - Smoke Test Suite")
    print("=" * 70)

    tests = [
        ("test_health", test_health),
        ("test_missing_department_header", test_missing_department_header),
        ("test_allowed_access", test_allowed_access),
        ("test_denied_access", test_denied_access),
        ("test_odata_select", test_odata_select),
        ("test_odata_filter", test_odata_filter),
        ("test_odata_orderby_desc", test_odata_orderby_desc),
        ("test_odata_skip_top", test_odata_skip_top),
        ("test_cross_domain_applications", test_cross_domain_applications),
    ]

    passed = 0

    for test_name, test_func in tests:
        test_func()
        print(f"PASS | {test_name}")
        passed += 1

    print("=" * 70)
    print(f"Smoke tests completed successfully: {passed}/{len(tests)}")


if __name__ == "__main__":
    run_all()
