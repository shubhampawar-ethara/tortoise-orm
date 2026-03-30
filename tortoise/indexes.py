from __future__ import annotations
from typing import TYPE_CHECKING, Any, cast
from pypika_tortoise.context import DEFAULT_SQL_CONTEXT
from pypika_tortoise.terms import Term, ValueWrapper
from tortoise.exceptions import ConfigurationError
from tortoise.expressions import Expression, ResolveContext
if TYPE_CHECKING:
    from tortoise.backends.base.schema_generator import BaseSchemaGenerator
    from tortoise.models import Model

class Index:
    """
    All kinds of index parent class, default is BTreeIndex.

    :param expressions: The expressions of on which the index is desired.
    :param fields: A tuple of names of the fields on which the index is desired.
    :param name: The name of the index.
    :raises ValueError: If params conflict.
    """
    INDEX_TYPE = ''

    def __init__(self, *expressions: Term | Expression, fields: tuple[str, ...] | list[str] | None=None, name: str | None=None) -> None:
        self.fields = list(fields or [])
        if not expressions and (not fields):
            raise ConfigurationError('At least one field or expression is required to define an index.')
        if expressions and fields:
            raise ConfigurationError('Index.fields and expressions are mutually exclusive.')
        self.name = name
        self.expressions = expressions
        self._expressions_resolved = False
        self.extra = ''

    def describe(self) -> dict:
        pass

    def deconstruct(self) -> tuple[str, list[Any], dict[str, Any]]:
        pass

    def index_name(self, schema_generator: BaseSchemaGenerator, model: type[Model]) -> str:
        pass

    def get_sql(self, schema_generator: BaseSchemaGenerator, model: type[Model], safe: bool) -> str:
        pass

    def resolve_expressions(self, model: type[Model]) -> None:
        pass

    @property
    def field_names(self) -> list[str]:
        pass

    def __repr__(self) -> str:
        argument = ''
        if self.expressions:
            argument += ', '.join(map(str, self.expressions))
        if (fields := self.fields):
            argument += f'fields={fields!r}'
        if (name := self.name):
            argument += f', name={name!r}'
        return self.__class__.__name__ + '(' + argument + ')'

    def __hash__(self) -> int:
        return hash((tuple(self.fields), self.name, tuple(self.expressions)))

    def __eq__(self, other: Any) -> bool:
        return type(self) is type(other) and self.__dict__ == other.__dict__

class PartialIndex(Index):

    def __init__(self, *expressions: Term | Expression, fields: tuple[str, ...] | list[str] | None=None, name: str | None=None, condition: dict | None=None) -> None:
        super().__init__(*expressions, fields=fields, name=name)
        self.condition = condition
        if condition:
            cond = ' WHERE '
            items = [f'{k} = {ValueWrapper(v)}' for k, v in condition.items()]
            cond += ' AND '.join(items)
            self.extra = cond

    def deconstruct(self) -> tuple[str, list[Any], dict[str, Any]]:
        pass