from __future__ import annotations
from collections.abc import Sequence
from typing import Any
from tortoise.exceptions import ConfigurationError
from tortoise.fields import Field

class TSVectorField(Field):
    SQL_TYPE = 'TSVECTOR'
    allows_generated = True

    def __init__(self, source_fields: Sequence[str] | str | None=None, config: str | None=None, weights: Sequence[str] | None=None, stored: bool=True, **kwargs: Any) -> None:
        if isinstance(source_fields, str):
            source_fields = (source_fields,)
        self.source_fields = tuple(source_fields or ())
        if not self.source_fields and stored:
            stored = False
        if 'generated' in kwargs and kwargs['generated'] != stored:
            raise ConfigurationError("TSVectorField 'generated' must match 'stored' when provided.")
        generated = kwargs.pop('generated', stored)
        if generated and (not self.source_fields):
            raise ConfigurationError('TSVectorField generated columns require source_fields.')
        super().__init__(generated=generated, **kwargs)
        self.config = config
        self.weights = tuple(weights) if weights is not None else None
        self.stored = stored
        if self.weights and (not self.source_fields):
            raise ConfigurationError('TSVectorField weights require source_fields.')
        if self.weights and len(self.weights) != len(self.source_fields):
            raise ConfigurationError('TSVectorField weights must match source_fields length.')

    def _quote_sql_literal(self, value: str) -> str:
        pass

    def _to_tsvector_sql(self, db_field: str) -> str:
        pass

    def _get_generated_sql(self) -> str | None:
        pass

    def describe(self, serializable: bool) -> dict:
        pass

    class _db_postgres:

        def __init__(self, field: TSVectorField) -> None:
            self.field = field

        @property
        def GENERATED_SQL(self) -> str | None:
            pass

class ArrayField(Field, list):

    def __init__(self, element_type: str='int', **kwargs: Any):
        super().__init__(**kwargs)
        self.element_type = element_type.upper()

    @property
    def SQL_TYPE(self) -> str:
        pass