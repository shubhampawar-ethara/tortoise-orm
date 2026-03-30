from __future__ import annotations
from collections.abc import Callable
from typing import TYPE_CHECKING, Any
from tortoise.connection import get_connection
from tortoise.exceptions import ConfigurationError
if TYPE_CHECKING:
    from tortoise import BaseDBAsyncClient, Model

class ConnectionRouter:

    def __init__(self) -> None:
        self._routers: list[type] = None

    def init_routers(self, routers: list[Callable]) -> None:
        pass

    def _router_func(self, model: type[Model], action: str) -> Any:
        pass

    def _db_route(self, model: type[Model], action: str) -> BaseDBAsyncClient | None:
        pass

    def db_for_read(self, model: type[Model]) -> BaseDBAsyncClient | None:
        pass

    def db_for_write(self, model: type[Model]) -> BaseDBAsyncClient | None:
        pass
router = ConnectionRouter()