from collections.abc import Mapping
from fractions import Fraction
from math import isfinite


_DEFAULT_WEIGHTS = {
    "README.md": 20,
    "LICENSE": 15,
    "CONTRIBUTING.md": 10,
    "CODE_OF_CONDUCT.md": 10,
    ".gitignore": 5,
    "pyproject.toml": 15,
    "tests/": 25,
}


def _weight_for(name: str, overrides: Mapping) -> Fraction:
    default = _DEFAULT_WEIGHTS.get(name, 1)
    weight = overrides.get(name, default)
    if (
        isinstance(weight, bool)
        or not isinstance(weight, (int, float))
        or weight <= 0
        or (isinstance(weight, float) and not isfinite(weight))
    ):
        weight = default
    return Fraction(weight)


def calculate_health_score(
    scan_results: dict, weights: Mapping[str, int | float] | None = None
) -> dict:
    """
    Calculate the weighted share of satisfied checks, from 0 to 100.

    Optional weights override individual checks. Invalid values use the
    defaults. Only supplied checks count; a missing check earns no credit.
    The tests directory must contain Python tests when that information
    is available. The found and missing fields still count checks.
    """

    total_checks = len(scan_results)

    if total_checks == 0:
        return {
            "score": 0,
            "grade": "N/A",
            "found": 0,
            "missing": 0,
        }

    overrides = weights if isinstance(weights, Mapping) else {}
    found = 0
    total_weight = found_weight = Fraction()

    for name, item in scan_results.items():
        weight = _weight_for(name, overrides)
        total_weight += weight
        if name == "tests/" and "has_test_files" in item:
            is_healthy = item["has_test_files"]
        else:
            is_healthy = item["exists"]

        if is_healthy:
            found += 1
            found_weight += weight

    missing = total_checks - found
    score = round(100 * found_weight / total_weight)

    if score >= 90:
        grade = "Excellent"
    elif score >= 75:
        grade = "Good"
    elif score >= 50:
        grade = "Needs Improvement"
    else:
        grade = "Poor"

    return {
        "score": score,
        "grade": grade,
        "found": found,
        "missing": missing,
    }
