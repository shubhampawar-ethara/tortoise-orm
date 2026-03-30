from __future__ import annotations
from dataclasses import dataclass
from functools import total_ordering
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from tortoise.migrations.migration import Migration

@dataclass(frozen=True, order=True)
class MigrationKey:
    app_label: str
    name: str

    def __str__(self) -> str:
        return f'{self.app_label}.{self.name}'

@total_ordering
class Node:

    def __init__(self, key: MigrationKey):
        self.key = key
        self.children: set[Node] = set()
        self.parents: set[Node] = set()

    def __eq__(self, other: object) -> bool:
        if isinstance(other, Node):
            return self.key == other.key
        return self.key == other

    def __lt__(self, other: object) -> bool:
        if isinstance(other, Node):
            return self.key < other.key
        return self.key < other

    def __hash__(self) -> int:
        return hash(self.key)

    def __getitem__(self, item: int) -> str:
        return (self.key.app_label, self.key.name)[item]

    def __str__(self) -> str:
        return str(self.key)

    def __repr__(self) -> str:
        return f'<{self.__class__.__name__}: ({self.key.app_label!r}, {self.key.name!r})>'

    def add_child(self, child: Node) -> None:
        pass

    def add_parent(self, parent: Node) -> None:
        pass

class DummyNode(Node):

    def __init__(self, key: MigrationKey, origin: MigrationKey, error_message: str):
        super().__init__(key)
        self.origin = origin
        self.error_message = error_message

    def raise_error(self) -> None:
        pass

class MigrationGraph:

    def __init__(self) -> None:
        self.node_map: dict[MigrationKey, Node] = {}
        self.nodes: dict[MigrationKey, Migration | None] = {}

    def add_node(self, key: MigrationKey, migration: Migration) -> None:
        pass

    def add_dummy_node(self, key: MigrationKey, origin: MigrationKey, error_message: str) -> None:
        pass

    def add_dependency(self, migration: MigrationKey, child: MigrationKey, parent: MigrationKey, *, skip_validation: bool=False) -> None:
        pass

    def validate_consistency(self) -> None:
        pass

    def root_nodes(self, app_label: str | None=None) -> list[MigrationKey]:
        pass

    def leaf_nodes(self, app_label: str | None=None) -> list[MigrationKey]:
        pass

    def forwards_plan(self, target: MigrationKey) -> list[MigrationKey]:
        pass

    def backwards_plan(self, target: MigrationKey) -> list[MigrationKey]:
        pass

    def _iterative_dfs(self, start: Node, *, forwards: bool) -> list[MigrationKey]:
        pass