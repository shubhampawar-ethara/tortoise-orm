from __future__ import annotations
import inspect
from collections.abc import Iterable
from copy import copy
from dataclasses import dataclass
from typing import Any, cast
from tortoise.fields.base import Field
from tortoise.fields.relational import BackwardFKRelation, ManyToManyFieldInstance, RelationalField
from tortoise.migrations.schema_generator.state_apps import StateApps
from tortoise.models import Model

@dataclass
class BaseEntityState:

    @classmethod
    def from_dict(cls, env) -> BaseEntityState:
        pass

@dataclass
class ModelState(BaseEntityState):
    name: str
    app: str
    table: str
    abstract: bool
    description: str
    options: dict[str, Any]
    bases: tuple[type, ...]
    pk_field_name: str
    fields: dict[str, Field]

    def clone(self) -> ModelState:
        pass

    def render(self, apps: StateApps, *, deepcopy_fields: bool=True) -> type[Model]:
        pass

    @classmethod
    def make_from_model(cls, app_label: str, model: type[Model]) -> ModelState:
        pass

def get_related_models(model: type[Model]) -> list[type[Model]]:
    pass

def _require_app_label(model: type[Model]) -> str:
    pass

def get_related_model_tuples(model: type[Model]) -> set[tuple[str, str]]:
    pass

def get_related_models_recursive(model: type[Model]) -> set[tuple[str, str]]:
    pass

@dataclass
class State:
    models: dict[tuple[str, str], ModelState]
    apps: StateApps

    def _find_related_models(self, app_label: str, model_name: str) -> set[tuple[str, str]]:
        pass

    def _reload(self, models_to_reload: set[tuple[str, str]]) -> None:
        pass

    def reload_model(self, app_label: str, model_name: str) -> None:
        pass

    def reload_models(self, model_tuples: Iterable[tuple[str, str]]) -> None:
        pass

    def validate_relations_initialized(self) -> None:
        """Verify that all registered models have had their relations fully initialized.

        Raises ``RuntimeError`` if any model still has ``_inited = False``, which
        indicates a relational field whose target was never resolved.  This acts as
        a safety-net for the deferred-init logic in ``StateApps._init_relations``.
        """
        pass

    def clone(self) -> State:
        pass