import json
from dataclasses import dataclass
from typing import Callable

MINIMUM_ATTENDANCE = 75.0


@dataclass
class Student:
    student_id: str
    name: str
    total_classes: int
    attended_classes: int

    def __post_init__(self) -> None:
        if not self.student_id.strip():
            raise ValueError("Student ID cannot be empty")

        if not self.name.strip():
            raise ValueError("Student name cannot be empty")

        if self.total_classes <= 0:
            raise ValueError("Total classes must be greater than zero")

        if self.attended_classes < 0:
            raise ValueError("Attended classes cannot be negative")

        if self.attended_classes > self.total_classes:
            raise ValueError("Attended classes cannot exceed total classes")


def calculate_percentage(student: Student) -> float:
    return (student.attended_classes / student.total_classes) * 100


def can_sit_exam(student: Student) -> bool:
    return calculate_percentage(student) >= MINIMUM_ATTENDANCE


def _student_to_dict(student: Student) -> dict[str, str | int | float]:
    return {
        "student_id": student.student_id,
        "name": student.name,
        "total_classes": student.total_classes,
        "attended_classes": student.attended_classes,
        "percentage": calculate_percentage(student),
    }


def export_to_json(
    students: list[Student],
    writer: Callable[[str], None],
) -> None:
    data = [_student_to_dict(student) for student in students]
    writer(json.dumps(data, indent=4))