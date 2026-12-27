from datetime import datetime

from app.sla import response_deadline


def test_p0_deadline_is_one_hour():
    assert response_deadline(datetime(2026, 1, 1, 9, 0), "P0") == datetime(2026, 1, 1, 10, 0)
