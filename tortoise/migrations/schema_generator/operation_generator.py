from __future__ import annotations
from collections.abc import Iterable, Sequence
from tortoise.fields.relational import ForeignKeyFieldInstance, ManyToManyFieldInstance
from tortoise.migrations.operations import CreateModel, CreateSchema, DeleteModel, DropSchema, RenameModel, TortoiseOperation
from tortoise.migrations.schema_generator.state import ModelState, State
from tortoise.migrations.schema_generator.state_diff import StateModelDiff, _model_signature
ModelKey = tuple[str, str]

class OperationGenerator:
    """Generate migration operations by comparing two State snapshots."""

    def __init__(self, old_state: State, new_state: State) -> None:
        self.old_state = old_state
        self.new_state = new_state

    def _filter_keys(self, keys: Iterable[ModelKey], app_labels: Sequence[str] | None) -> list[ModelKey]:
        pass

    def _match_renamed_models(self, old_keys: list[ModelKey], new_keys: list[ModelKey]) -> dict[ModelKey, ModelKey]:
        pass

    def _create_model_operation(self, model_state: ModelState) -> CreateModel:
        pass

    @staticmethod
    def _sort_by_dependencies(keys: list[ModelKey], state: State) -> list[ModelKey]:
        """Sort model keys so that FK/M2M dependencies come before dependents."""
        pass

    @staticmethod
    def _collect_schemas(state: State) -> set[str]:
        """Collect all unique schema names used in a state."""
        pass

    def generate(self, app_labels: Sequence[str] | None=None) -> list[TortoiseOperation]:
        pass