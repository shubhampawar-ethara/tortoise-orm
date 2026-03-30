from __future__ import annotations
import functools
import os
import sys
from datetime import datetime, time, tzinfo
from zoneinfo import ZoneInfo as _ZoneInfo
from zoneinfo import ZoneInfoNotFoundError
if sys.version_info >= (3, 12):
    from datetime import UTC
else:
    from datetime import timezone
    UTC = timezone.utc

class ZoneInfo(_ZoneInfo):

    @property
    def zone(self) -> str:
        pass

def parse_timezone(zone: str) -> tzinfo:
    pass

@functools.cache
def get_use_tz() -> bool:
    """
    Get use_tz from env set in Tortoise config.
    """
    pass

@functools.cache
def get_timezone() -> str:
    """
    Get timezone from env set in Tortoise config.
    """
    pass

def now() -> datetime:
    """
    Return a datetime.datetime, aware or naive depending on use_tz setting.

    When use_tz=True, returns an aware datetime in UTC.
    When use_tz=False, returns a naive datetime.
    """
    pass

@functools.cache
def get_default_timezone() -> tzinfo:
    """
    Return the default time zone as a tzinfo instance.

    This is the time zone defined by Tortoise config.
    """
    pass

def _reset_timezone_cache() -> None:
    """Reset timezone cache. For internal use only."""
    pass

def _get_or_parse_timezone(timezone: tzinfo | str | None=None) -> tzinfo:
    """
    If timezone is None return get_default_timezone()
    else if timezone is tzinfo object, return it;
    else parse string to ZoneInfo instance.
    """
    pass

def localtime(value: datetime | None=None, timezone: tzinfo | str | None=None) -> datetime:
    """
    Convert an aware datetime.datetime to local time.

    Only aware datetime are allowed. When value is omitted, it defaults to
    now().

    Local time is defined by the current time zone, unless another time zone
    is specified.

    :raises ValueError: when value is naive datetime
    """
    pass

def is_aware(value: datetime | time) -> bool:
    """
    Determine if a given datetime.datetime or datetime.time is aware.

    The concept is defined in Python's docs:
    https://docs.python.org/library/datetime.html#datetime.tzinfo

    Assuming value.tzinfo is either None or a proper datetime.tzinfo,
    value.utcoffset() implements the appropriate logic.
    """
    pass

def is_naive(value: datetime | time) -> bool:
    """
    Determine if a given datetime.datetime or datetime.time is naive.

    The concept is defined in Python's docs:
    https://docs.python.org/library/datetime.html#datetime.tzinfo

    Assuming value.tzinfo is either None or a proper datetime.tzinfo,
    value.utcoffset() implements the appropriate logic.
    """
    pass

def make_aware(value: datetime, timezone: tzinfo | str | None=None, is_dst: bool | None=None) -> datetime:
    """
    Make a naive datetime.datetime in a given time zone aware.

    :raises ValueError: when value is not naive datetime
    """
    pass

def make_naive(value: datetime, timezone: tzinfo | str | None=None) -> datetime:
    """
    Make an aware datetime.datetime naive in a given time zone.

    :raises ValueError: when value is naive datetime
    """
    pass