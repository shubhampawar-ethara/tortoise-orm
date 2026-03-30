from __future__ import annotations
from collections.abc import Iterable
from typing import TYPE_CHECKING
from tortoise.fields.relational import ForeignKeyFieldInstance, ManyToManyFieldInstance, OneToOneFieldInstance
from tortoise.indexes import Index
from tortoise.migrations.constraints import CheckConstraint, UniqueConstraint
from tortoise.migrations.operations import AddConstraint, AddField, AddIndex, AlterField, AlterModelOptions, RemoveConstraint, RemoveField, RemoveIndex, RenameConstraint, RenameField, RenameIndex, TortoiseOperation
if TYPE_CHECKING:
    from tortoise.fields.base import Field
    from tortoise.migrations.schema_generator.state import ModelState

def _normalize_indexes(value: object) -> list[Index]:
    """Normalise raw index tuples/Index objects into a flat list of Index instances."""
    pass

def _index_signature(index: Index) -> tuple:
    """Return a hashable identity tuple for an Index (ignoring its name)."""
    pass

def _normalize_unique_together(value: object) -> list[tuple[str, ...]]:
    pass

def _normalize_constraints(value: object) -> list[UniqueConstraint | CheckConstraint]:
    pass
RELATION_FIELDS = (ForeignKeyFieldInstance, OneToOneFieldInstance, ManyToManyFieldInstance)

def _field_signature(field: Field) -> dict[str, object]:
    pass

def _field_signature_for_rename(field: Field) -> dict[str, object]:
    pass

def _model_options_for_compare(options: dict[str, object]) -> dict[str, object]:
    pass

def _base_signature(bases: Iterable[type]) -> list[str]:
    pass

def _model_signature(model_state: ModelState) -> dict[str, object]:
    pass

class StateModelDiff:

    def __init__(self, old_state: ModelState, new_state: ModelState) -> None:
        self.old_state = old_state
        self.new_state = new_state

    def generate_operations(self) -> list[TortoiseOperation]:
        pass

    @staticmethod
    def _normalize_indexes_with_explicit(value: object) -> list[tuple[Index, bool]]:
        """Like _normalize_indexes but tracks whether each item was an explicit Index."""
        pass

    def _generate_index_operations(self) -> list[TortoiseOperation]:
        pass

    def _generate_constraint_operations(self) -> list[TortoiseOperation]:
        pass

class StateFieldDiff:

    def __init__(self, old_state: ModelState, new_state: ModelState) -> None:
        self.old_state = old_state
        self.new_state = new_state

    def _generated_field_recreate_ops(self, field_name: str, field: Field) -> list[TortoiseOperation]:
        pass

    def generate_operations(self) -> list[TortoiseOperation]:
        pass