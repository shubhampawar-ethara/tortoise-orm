from __future__ import annotations
import importlib
import warnings
from collections.abc import Callable, Iterable, Iterator
from copy import copy
from inspect import isclass
from itertools import chain
from types import ModuleType
from typing import Any, cast
from pypika_tortoise import Query, Table
from tortoise.connection import ConnectionHandler
from tortoise.exceptions import ConfigurationError
from tortoise.fields.relational import BackwardFKRelation, BackwardOneToOneRelation, ForeignKeyFieldInstance, ManyToManyFieldInstance, OneToOneFieldInstance
from tortoise.filters import get_m2m_filters
from tortoise.models import Model

class Apps:

    def __init__(self, config: dict[str, dict[str, Any]] | None, connections: ConnectionHandler, table_name_generator: Callable[[type[Model]], str] | None=None, *, validate_connections: bool=True) -> None:
        self.apps: dict[str, dict[str, type[Model]]] = {}
        self._config = config or {}
        self._connections = connections
        self._table_name_generator = table_name_generator
        self._validate_connections = validate_connections
        if self._config:
            self._load_from_config()

    @staticmethod
    def _discover_models(models_path: ModuleType | str, app_label: str) -> list[type[Model]]:
        pass

    def init_app(self, label: str, module_list: Iterable[ModuleType | str], _init_relations: bool=True) -> dict[str, type[Model]]:
        pass

    def _load_from_config(self) -> None:
        pass

    def _build_initial_querysets(self) -> None:
        pass

    def _init_relations(self) -> None:
        pass

    def get_model_reference(self, model: type[Model]) -> str:
        pass

    def get_model(self, app_label: str, model_name: str) -> type[Model]:
        pass

    def get_models_iterable(self) -> Iterable[type[Model]]:
        pass

    def clear(self) -> None:
        pass

    def __contains__(self, key: str) -> bool:
        return key in self.apps

    def __iter__(self) -> Iterator[str]:
        return self.apps.__iter__()

    def values(self) -> Iterable[dict[str, type[Model]]]:
        pass

    def items(self) -> Iterable[tuple[str, dict[str, type[Model]]]]:
        pass

    def keys(self) -> Iterable[str]:
        pass

    def __getitem__(self, key: str) -> dict[str, type[Model]]:
        return self.apps[key]

    def __setitem__(self, key: str, value: dict[str, type[Model]]) -> None:
        self.apps[key] = value