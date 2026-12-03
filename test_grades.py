import pytest
from grades import calculate_average, get_highest_grade, is_valid_grade, get_status


def test_calculate_average_multiple():
    assert calculate_average([80, 90, 100]) == 90.0


def test_calculate_average_empty():
    assert calculate_average([]) == 0


def test_calculate_average_single():
    assert calculate_average([75]) == 75.0


def test_get_highest_grade_multiple():
    assert get_highest_grade([45, 92, 78]) == 92


def test_get_highest_grade_empty():
    assert get_highest_grade([]) == 0


def test_get_highest_grade_single():
    assert get_highest_grade([60]) == 60


def test_is_valid_grade_valid_boundaries():
    assert is_valid_grade(0) is True
    assert is_valid_grade(50) is True
    assert is_valid_grade(100) is True


def test_is_valid_grade_invalid_and_boolean():
    assert is_valid_grade(-1) is False
    assert is_valid_grade(101) is False
    assert is_valid_grade(True) is False
    assert is_valid_grade(False) is False
    assert is_valid_grade("85") is False


def test_get_status_passed_boundary():
    assert get_status(60) == "Passed"
    assert get_status(100) == "Passed"


def test_get_status_failed_boundary():
    assert get_status(59) == "Failed"
    assert get_status(0) == "Failed"