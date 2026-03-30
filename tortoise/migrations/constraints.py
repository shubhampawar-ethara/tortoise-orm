from __future__ import annotations
from dataclasses import dataclass

@dataclass(frozen=True)
class UniqueConstraint:
    fields: tuple[str, ...]
    name: str | None = None
    condition: str | None = None

    def deconstruct(self) -> tuple[str, list, dict]:
        pass

@dataclass(frozen=True)
class CheckConstraint:
    check: str
    name: str

    def deconstruct(self) -> tuple[str, list, dict]:
        pass