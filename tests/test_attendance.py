
import pytest

from attendance import Student, calculate_percentage, can_sit_exam


def test_calculate_percentage():
    student = Student("S101", "Ali", 40, 35)
    assert calculate_percentage(student) == 87.5


def test_zero_attendance():
    student = Student("S102", "Ahmed", 40, 0)
    assert calculate_percentage(student) == 0.0


def test_full_attendance():
    student = Student("S103", "Sara", 40, 40)
    assert calculate_percentage(student) == 100.0


def test_exam_eligibility():
    student = Student("S104", "Ayesha", 40, 35)
    assert can_sit_exam(student) is True


def test_exam_not_eligible():
    student = Student("S105", "Usman", 40, 20)
    assert can_sit_exam(student) is False


def test_minimum_attendance():
    student = Student("S106", "Hina", 40, 30)
    assert can_sit_exam(student) is True


@pytest.mark.parametrize(
    "attended,total",
    [(0, 40), (20, 40), (30, 40), (40, 40)],
)
def test_different_attendance(attended, total):
    student = Student("S107", "Bilal", total, attended)
    assert calculate_percentage(student) == attended / total * 100


def test_invalid_attendance():
    with pytest.raises(ValueError):
        Student("S108", "Ali", 40, 45)
