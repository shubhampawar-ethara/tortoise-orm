from __future__ import annotations
from collections.abc import Callable
from enum import Enum
from typing import TypeVar
T = TypeVar('T')
FuncType = Callable[[T], T]
Signals = Enum('Signals', ['pre_save', 'post_save', 'pre_delete', 'post_delete'])

def post_save(*senders) -> FuncType:
    """
    Register given models post_save signal.

    :param senders: Model class
    """
    pass

def pre_save(*senders) -> FuncType:
    """
    Register given models pre_save signal.

    :param senders: Model class
    """
    pass

def pre_delete(*senders) -> FuncType:
    """
    Register given models pre_delete signal.

    :param senders: Model class
    """
    pass

def post_delete(*senders) -> FuncType:
    """
    Register given models post_delete signal.

    :param senders: Model class
    """
    pass