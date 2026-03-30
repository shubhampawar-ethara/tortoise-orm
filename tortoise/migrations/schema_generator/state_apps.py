from __future__ import annotations
from typing import TYPE_CHECKING, cast
if TYPE_CHECKING:
    from tortoise.migrations.schema_generator.state import ModelState
from pypika_tortoise import Query, Table
from tortoise.apps import Apps
from tortoise.connection import ConnectionHandler
from tortoise.context import get_current_context
from tortoise.models import Model

class StateApps(Apps):

    def __init__(self, default_connections: dict[str, str] | None=None, connections: ConnectionHandler | None=None) -> None:
        if connections is None:
            ctx = get_current_context()
            connections = ctx.connections if ctx is not None else ConnectionHandler()
        super().__init__({}, connections)
        self._default_connections = default_connections or {}

    def register_model(self, app_label: str, model: type[Model]) -> None:
        pass

    def _init_relations(self) -> None:
        """Override to gracefully skip relations whose target model hasn't been
        registered yet.  This happens when ``CreateModel`` operations are sorted
        alphabetically and a model with a FK is processed before the FK target.
        Models with unresolved relations are left with ``_inited = False`` so
        they will be fully initialised on the next ``_reload`` call once the
        target model exists."""
        pass

    def _build_initial_querysets(self) -> None:
        pass

    def unregister_model(self, app_label: str, model_name: str) -> None:
        pass

    def split_reference(self, reference: str | type[Model]) -> tuple[str, str]:
        pass

    def get_model(self, app_label: str, model_name: str | None=None) -> type[Model]:
        pass

    def clone(self, model_states: dict[tuple[str, str], ModelState] | None=None) -> StateApps:
        pass