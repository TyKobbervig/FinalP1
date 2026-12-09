"""Part 1 test scaffold: suggested case counts; refer to the task contracts and practice."""

from copy import deepcopy

from task_a_badge_scans import duplicate_badges_scan, duplicate_badges_set
from task_b_service_routes import find_route
from task_c_support_ranking import rank_support
from assessment_data import SCANS, GRAPH, RESOURCES, PROFILE, WEIGHTS

TEST_TASK = "ALL"  # Select "A", "B", "C", or "ALL" for the work you are checking.


def test_a_empty_input():
    """Completed example: both approaches should report no duplicates."""
    records = []
    expected = []

    actual_scan = duplicate_badges_scan(records)
    actual_set = duplicate_badges_set(records)

    assert actual_scan == expected
    assert actual_set == expected


def test_a_reporting_and_preservation():
    """Check badge identity, first-repeat order and unchanged input."""

    records_copy = deepcopy(SCANS)

    expected = ["R204", "R101", "R330"]

    assert duplicate_badges_scan(SCANS) == expected
    assert duplicate_badges_set(SCANS) == expected

    triple = [
        {"badge_id": "A", "name": "One"},
        {"badge_id": "A", "name": "One"},
        {"badge_id": "A", "name": "One"},
    ]

    assert duplicate_badges_scan(triple) == ["A"]
    assert duplicate_badges_set(triple) == ["A"]

    same_name = [
        {"badge_id": "A1", "name": "Sam"},
        {"badge_id": "B1", "name": "Sam"},
    ]

    assert duplicate_badges_scan(same_name) == []
    assert duplicate_badges_set(same_name) == []

    changed_name = [
        {"badge_id": "A1", "name": "Sam"},
        {"badge_id": "A1", "name": "Samuel"},
    ]

    assert duplicate_badges_scan(changed_name) == ["A1"]
    assert duplicate_badges_set(changed_name) == ["A1"]

    assert SCANS == records_copy


def test_b_routes_and_closures():
    """Check a normal route, a reroute and an unreachable goal."""

    assert find_route(GRAPH, "Welcome", "Pickup") == [
        "Welcome",
        "Reception",
        "Shortcut",
        "Pickup",
    ]

    assert find_route(
        GRAPH,
        "Welcome",
        "Pickup",
        ["Shortcut"]
    ) == [
        "Welcome",
        "Reception",
        "Hall",
        "Storage",
        "Pickup",
    ]

    assert find_route(
        GRAPH,
        "Welcome",
        "Pickup",
        ["Shortcut", "Storage"]
    ) is None


def test_b_boundaries_and_preservation():
    """Check route boundaries and independent source preservation."""

    graph_copy = deepcopy(GRAPH)

    assert find_route(
        GRAPH,
        "Welcome",
        "Welcome"
    ) == ["Welcome"]

    assert find_route(
        GRAPH,
        "Welcome",
        "Welcome",
        ["Welcome"]
    ) is None

    assert find_route(
        GRAPH,
        "Welcome",
        "Annex"
    ) is None

    route = find_route(
        GRAPH,
        "Welcome",
        "Pickup",
        ["Shortcut"]
    )

    assert "Shortcut" not in route

    assert GRAPH == graph_copy



def test_c_rankings_and_scores ():
    """Check late candidates, an independent denominator and the exact tie."""

    ranked = rank_support(
        RESOURCES,
        PROFILE,
        WEIGHTS,
        len(RESOURCES)
    )

    ids = [row["id"] for row in ranked]
    
    print(ids)

    assert ids == [
        "H01",
        "H03",
        "H04",
        "H05",
        "H02",
        "H06",
    ]

    h04 = next(row for row in ranked if row["id"] == "H04")

    assert h04["union_weight"] == 5
    assert h04["score"] == 3 / 5

    assert ids[0] == "H01"
    assert ids[1] == "H03"


def test_c_boundaries_and_preservation():
    """Check result limits, missing tags and unchanged source inputs."""

    resources_copy = deepcopy(RESOURCES)

    assert rank_support(
        RESOURCES,
        PROFILE,
        WEIGHTS,
        0
    ) == []

    assert len(
        rank_support(
            RESOURCES,
            PROFILE,
            WEIGHTS,
            100
        )
    ) == len(RESOURCES)

    assert rank_support(
        [],
        PROFILE,
        WEIGHTS,
        5
    ) == []

    no_tags = [
        {"id": "X1", "title": "No Tags", "tags": None}
    ]

    result = rank_support(
        no_tags,
        PROFILE,
        WEIGHTS,
        1
    )

    assert result[0]["score"] == 0.0

    duplicate_tags = [
        {
            "id": "X2",
            "title": "Duplicate Tags",
            "tags": [
                "account",
                "account",
                "urgent",
                "urgent",
            ],
        }
    ]

    result = rank_support(
        duplicate_tags,
        PROFILE,
        WEIGHTS,
        1
    )

    assert result[0]["score"] == 1.0

    assert RESOURCES == resources_copy


def main():
    """Run the selected task checks independently of unfinished task tests."""

    if TEST_TASK not in ("A", "B", "C", "ALL"):
        raise ValueError('TEST_TASK must be "A", "B", "C", or "ALL"')

    if TEST_TASK in ("A", "ALL"):
        test_a_empty_input()
        test_a_reporting_and_preservation()

    if TEST_TASK in ("B", "ALL"):
        test_b_routes_and_closures()
        test_b_boundaries_and_preservation()

    if TEST_TASK in ("C", "ALL"):
        test_c_rankings_and_scores()
        test_c_boundaries_and_preservation()

    print("Selected Part 1 checks passed:", TEST_TASK)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run tests without Python optimization (-O).")

    main()
