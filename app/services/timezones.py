"""Central business-time helpers.

Attendance timestamps are persisted as naïve UTC values for compatibility with
the existing database.  This module is the single boundary where they become
UAE-facing values.
"""

from datetime import date, datetime, time, timezone
from zoneinfo import ZoneInfo


UAE_TIMEZONE = ZoneInfo("Asia/Dubai")


def utc_now_naive():
    """Return the current UTC time in the app's existing naïve storage format."""
    return datetime.now(timezone.utc).replace(tzinfo=None)


def uae_now():
    return datetime.now(UAE_TIMEZONE)


def uae_today():
    return uae_now().date()


def utc_to_uae(value):
    """Interpret legacy naïve timestamps as UTC and return an aware UAE value."""
    if value is None:
        return None
    if value.tzinfo is None:
        value = value.replace(tzinfo=timezone.utc)
    return value.astimezone(UAE_TIMEZONE)


def uae_local_to_utc_naive(work_date: date, local_time: time):
    """Convert a UAE date/time supplied in a correction form to stored UTC."""
    return datetime.combine(work_date, local_time, tzinfo=UAE_TIMEZONE).astimezone(timezone.utc).replace(tzinfo=None)


def format_uae_time(value):
    local_value = utc_to_uae(value)
    return local_value.strftime("%H:%M") if local_value else "—"


def format_uae_date(value):
    local_value = utc_to_uae(value)
    return local_value.strftime("%d/%m/%Y") if local_value else "—"


def format_uae_datetime(value):
    local_value = utc_to_uae(value)
    return local_value.strftime("%d/%m/%Y · %H:%M") if local_value else "—"
