# Attendance Tracker

A simple Python module to manage student attendance.

## Features
- Store student details.
- Calculate attendance percentage.
- Check exam eligibility.
- Validate student attendance records.
- Export attendance data as JSON (coming next).

## Requirements
- Python 3.12
- pytest
- ruff
- mypy

## Run Tests

Run this command:

    python -m pytest -v

## Code Quality

Run these commands:

    ruff check .
    mypy attendance.py

## Exam Eligibility

A student needs at least 75% attendance to sit in the exam.