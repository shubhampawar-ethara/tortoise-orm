from __future__ import annotations
import datetime as dt
import functools
import importlib
import inspect
import re
import uuid
from collections.abc import Iterable
from dataclasses import dataclass
from dataclasses import field as dataclass_field
from decimal import Decimal
from enum import Enum
from pathlib import Path
from typing import Any
from pypika_tortoise.context import DEFAULT_SQL_CONTEXT
from tortoise.indexes import Index
from tortoise.migrations.constraints import CheckConstraint, UniqueConstraint
from tortoise.migrations.operations import AddConstraint, AddField, AddIndex, AlterField, AlterModelOptions, CreateModel, CreateSchema, DeleteModel, DropSchema, Operation, RemoveConstraint, RemoveField, RemoveIndex, RenameConstraint, RenameField, RenameIndex, RenameModel, RunPython, SQLOperation
_MIGRATION_SLUG_RE = re.compile('[^a-z0-9_]+')

def slugify_migration_name(value: str) -> str:
    pass

def format_migration_name(number: int, name: str) -> str:
    pass

def migrations_module_path(module_name: str) -> Path:
    pass

@dataclass
class ImportManager:
    imports: dict[str, set[str]] = dataclass_field(default_factory=dict)
    modules: set[str] = dataclass_field(default_factory=set)
    uses_fields_module: bool = False
    uses_indexes: set[str] = dataclass_field(default_factory=set)
    uses_constraints: set[str] = dataclass_field(default_factory=set)

    def add_from(self, module: str, name: str) -> None:
        pass

    def add_module(self, module: str) -> None:
        pass

    def add_fields_alias(self) -> None:
        pass

    def add_index_class(self, name: str) -> None:
        pass

    def add_constraint_class(self, name: str) -> None:
        pass

    def render(self) -> list[str]:
        pass

def _resolve_import(value: Any) -> tuple[str, str, bool]:
    pass

def render_value(value: Any, imports: ImportManager) -> str:
    pass

def _render_call(path: str, args: list[Any], kwargs: dict[str, Any], imports: ImportManager) -> str:
    pass

class MigrationWriter:

    def __init__(self, name: str, app_label: str, operations: Iterable[Operation], *, dependencies: list[tuple[str, str]] | None=None, run_before: list[tuple[str, str]] | None=None, replaces: list[tuple[str, str]] | None=None, initial: bool | None=None, migrations_module: str | None=None) -> None:
        self.name = name
        self.app_label = app_label
        self.operations = list(operations)
        self.dependencies = dependencies or []
        self.run_before = run_before or []
        self.replaces = replaces or []
        self.initial = initial
        self.migrations_module = migrations_module

    def path(self) -> Path:
        pass

    def write(self) -> Path:
        pass

    def as_string(self) -> str:
        pass

    def _format_operation(self, operation: Operation, imports: ImportManager, *, indent: str) -> list[str]:
        pass

    def _render_field(self, field: Any, imports: ImportManager) -> str:
        pass

    def _render_index(self, index: Any, imports: ImportManager) -> str:
        pass

    def _render_constraint(self, constraint: UniqueConstraint | CheckConstraint, imports: ImportManager) -> str:
        pass

    def _render_model_options(self, options: dict[str, Any], imports: ImportManager) -> str:
        pass

    def _format_create_model(self, operation: CreateModel, imports: ImportManager, *, indent: str) -> list[str]:
        pass