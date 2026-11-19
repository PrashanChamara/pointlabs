from datetime import datetime

from app.services.timezones import format_uae_date, format_uae_time, utc_to_uae


def test_utc_attendance_is_displayed_in_uae_time_without_mutating_storage():
    stored = datetime(2026, 11, 19, 20, 30)
    local = utc_to_uae(stored)
    assert stored == datetime(2026, 11, 19, 20, 30)
    assert local.strftime("%Y-%m-%d %H:%M %z") == "2026-11-20 00:30 +0400"
    assert format_uae_date(stored) == "20/11/2026"
    assert format_uae_time(stored) == "00:30"
