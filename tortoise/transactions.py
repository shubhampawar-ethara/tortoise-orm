from __future__ import annotations
from collections.abc import Callable
from functools import wraps
from typing import TYPE_CHECKING, TypeVar, cast
from tortoise.connection import get_connections
from tortoise.exceptions import ParamsError
if TYPE_CHECKING:
    from tortoise.backends.base.client import BaseDBAsyncClient, TransactionContext
T = TypeVar('T')
FuncType = Callable[..., T]
F = TypeVar('F', bound=FuncType)

def _get_connection(connection_name: str | None) -> BaseDBAsyncClient:
    pass

def in_transaction(connection_name: str | None=None) -> TransactionContext:
    """
    Transaction context manager.

    You can run your code inside ``async with in_transaction():`` statement to run it
    into one transaction. If error occurs transaction will rollback.

    :param connection_name: name of connection to run with, optional if you have only
                            one db connection
    """
    pass

def atomic(connection_name: str | None=None) -> Callable[[F], F]:
    """
    Transaction decorator.

    You can wrap your function with this decorator to run it into one transaction.
    If error occurs transaction will rollback.

    :param connection_name: name of connection to run with, optional if you have only
                            one db connection
    """
    pass