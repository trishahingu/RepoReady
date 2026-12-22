import pytest

from repoready.scanner import REQUIRED_FILES
from repoready.scorer import calculate_health_score


@pytest.mark.parametrize(("present", "expected"), [("README.md", 20), ("tests/", 25)])
def test_default_weights_reward_different_checks(present, expected):
    results = {name: {"exists": name == present} for name in (*REQUIRED_FILES, "tests/")}
    results["tests/"]["has_test_files"] = present == "tests/"

    assert calculate_health_score(results) == {
        "score": expected,
        "grade": "Poor",
        "found": 1,
        "missing": 6,
    }


def test_custom_weights_and_unknown_checks():
    results = {"README.md": {"exists": True}, "example": {"exists": False}}
    weights = {"README.md": 3, "not scanned": 100}

    assert calculate_health_score(results, weights) == {
        "score": 75,
        "grade": "Good",
        "found": 1,
        "missing": 1,
    }
    assert weights == {"README.md": 3, "not scanned": 100}


@pytest.mark.parametrize("invalid", [None, False, True, 0, -1, "20", float("nan"), float("inf")])
def test_invalid_weight_uses_default(invalid):
    results = {"README.md": {"exists": True}, "LICENSE": {"exists": False}}

    assert calculate_health_score(results, {"README.md": invalid})["score"] == 57


def test_non_mapping_weight_config_uses_defaults():
    results = {"README.md": {"exists": True}, "LICENSE": {"exists": False}}

    assert calculate_health_score(results, ["README.md"])["score"] == 57


def test_large_finite_weights_and_missing_checks():
    results = {"README.md": {"exists": True}, "LICENSE": {"exists": False}}
    weights = {"README.md": 1e308, "LICENSE": 1e308}

    assert calculate_health_score(results, weights)["score"] == 50
    results["README.md"]["exists"] = False
    assert calculate_health_score(results, weights)["score"] == 0
    results["README.md"]["exists"] = results["LICENSE"]["exists"] = True
    assert calculate_health_score(results, weights)["score"] == 100
