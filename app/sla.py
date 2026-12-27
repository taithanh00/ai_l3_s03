"""Tính hạn phản hồi ticket theo mức ưu tiên."""
from datetime import datetime, timedelta

RESPONSE_HOURS = {"P0": 1, "P1": 4, "P2": 24}


def response_deadline(created_at: datetime, priority: str) -> datetime:
    """Trả về thời điểm muộn nhất phải phản hồi ticket."""
    if priority not in RESPONSE_HOURS:
        raise ValueError(f"Mức ưu tiên không hợp lệ: {priority}")
    return created_at + timedelta(hours=RESPONSE_HOURS[priority])
