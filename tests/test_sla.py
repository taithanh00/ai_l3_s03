from datetime import datetime, timedelta

import pytest

from app.sla import is_overdue, response_deadline


def test_p0_deadline_is_one_hour():
    assert response_deadline(datetime(2026, 1, 1, 9, 0), "P0") == datetime(2026, 1, 1, 10, 0)


@pytest.mark.parametrize(
    ("priority", "expected"),
    [
        ("P1", datetime(2026, 1, 1, 13, 0)),
        ("P2", datetime(2026, 1, 2, 9, 0)),
    ],
)
def test_response_deadline_per_priority(priority, expected):
    assert response_deadline(datetime(2026, 1, 1, 9, 0), priority) == expected


@pytest.mark.parametrize(
    ("created_at", "expected"),
    [
        (datetime(2026, 1, 1, 23, 30), datetime(2026, 1, 2, 0, 30)),
        (datetime(2026, 1, 31, 23, 30), datetime(2026, 2, 1, 0, 30)),
        (datetime(2026, 12, 31, 23, 30), datetime(2027, 1, 1, 0, 30)),
    ],
)
def test_response_deadline_crosses_calendar_boundary(created_at, expected):
    assert response_deadline(created_at, "P0") == expected


@pytest.mark.parametrize("priority", ["P3", "", "p0"])
def test_response_deadline_rejects_invalid_priority(priority):
    with pytest.raises(ValueError, match=f"Mức ưu tiên không hợp lệ: {priority}"):
        response_deadline(datetime(2026, 1, 1, 9, 0), priority)


@pytest.mark.parametrize(("priority", "hours"), [("P0", 1), ("P1", 4), ("P2", 24)])
@pytest.mark.parametrize(
    ("offset", "expected"),
    [
        (timedelta(microseconds=-1), False),
        (timedelta(0), False),
        (timedelta(microseconds=1), True),
    ],
)
def test_is_overdue_around_deadline(priority, hours, offset, expected):
    created_at = datetime(2026, 1, 1, 9, 0)
    now = created_at + timedelta(hours=hours) + offset
    assert is_overdue(created_at, priority, now) is expected


def test_is_overdue_rejects_invalid_priority():
    created_at = datetime(2026, 1, 1, 9, 0)
    with pytest.raises(ValueError, match="Mức ưu tiên không hợp lệ: P3"):
        is_overdue(created_at, "P3", created_at)
