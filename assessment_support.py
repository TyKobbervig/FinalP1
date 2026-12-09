"""Part 1 support-function shells; practice implementations may be reused."""

from math import isfinite


def tags_for(resource):
    """Return distinct tags; missing or None tags mean an empty set."""
    tags = resource.get("tags")

    if tags is None:
        return set()

    return set(tags)


def validate_weights(weights):
    """Reject nonnumeric, Boolean, negative or nonfinite weights with ValueError."""
    for weight in weights.values():
        if isinstance(weight, bool):
            raise ValueError("Weight cannot be a Boolean.")

        if not isinstance(weight, (int, float)):
            raise ValueError("Weight must be numeric.")

        if not isfinite(weight):
            raise ValueError("Weight must be finite.")

        if weight < 0:
            raise ValueError("Weight cannot be negative.")


def require_limit(k):
    """Require a nonnegative integer limit, excluding Booleans; otherwise raise ValueError."""
    if isinstance(k, bool) or not isinstance(k, int) or k < 0:
        raise ValueError("Limit must be a nonnegative integer.")

    return k


def validate_route_request(graph, start, goal, blocked):
    """Reject unknown endpoints, blocked names or adjacency references with ValueError."""

    if start not in graph:
        raise ValueError(f"Unknown start: {start}")

    if goal not in graph:
        raise ValueError(f"Unknown goal: {goal}")

    for name in blocked:
        if name not in graph:
            raise ValueError(f"Unknown blocked location: {name}")

    for node, neighbors in graph.items():
        for neighbor in neighbors:
            if neighbor not in graph:
                raise ValueError(
                    f"Unknown adjacency reference: {neighbor}"
                )