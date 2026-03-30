from __future__ import annotations
import datetime
import time
from collections.abc import Sequence
from datetime import timedelta
from decimal import Decimal
from typing import Any
_escape_table = [chr(x) for x in range(128)]
_escape_table[0] = '\\0'
_escape_table[ord('\\')] = '\\\\'
_escape_table[ord('\n')] = '\\n'
_escape_table[ord('\r')] = '\\r'
_escape_table[ord('\x1a')] = '\\Z'
_escape_table[ord('"')] = '\\"'
_escape_table[ord("'")] = "\\'"

def _escape_unicode(value: str, mapping=None) -> str:
    """escapes *value* without adding quote.

    Value should be unicode
    """
    pass
escape_string = _escape_unicode

def escape_item(val: Any, mapping=None) -> str:
    pass

def escape_dict(val: dict, mapping=None) -> dict:
    pass

def escape_sequence(val: Sequence, mapping=None) -> str:
    pass

def escape_set(val: set, mapping=None) -> str:
    pass

def escape_bool(value: bool, mapping=None) -> str:
    pass

def escape_object(value: Any, mapping=None) -> str:
    pass

def escape_int(value: int, mapping=None) -> str:
    pass

def escape_float(value: float, mapping=None) -> str:
    pass

def escape_unicode(value: str, mapping=None) -> str:
    pass

def escape_str(value: str, mapping=None) -> str:
    pass

def escape_None(value: None, mapping=None) -> str:
    pass

def escape_timedelta(obj: timedelta, mapping=None) -> str:
    pass

def escape_time(obj: datetime.datetime, mapping=None) -> str:
    pass

def escape_datetime(obj: datetime.datetime, mapping=None) -> str:
    pass

def escape_date(obj: datetime.date, mapping=None) -> str:
    pass

def escape_struct_time(obj: time.struct_time, mapping=None) -> str:
    pass

def _convert_second_fraction(s) -> int:
    pass
encoders = {bool: escape_bool, int: escape_int, float: escape_float, str: escape_str, tuple: escape_sequence, list: escape_sequence, set: escape_sequence, frozenset: escape_sequence, dict: escape_dict, type(None): escape_None, datetime.date: escape_date, datetime.datetime: escape_datetime, datetime.timedelta: escape_timedelta, datetime.time: escape_time, time.struct_time: escape_struct_time, Decimal: escape_object}