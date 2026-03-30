from __future__ import annotations
from typing import Any
from tortoise.backends.base.schema_generator import BaseSchemaGenerator
from tortoise.converters import encoders
from tortoise.schema_quoting import SqliteQuotingMixin

class SqliteSchemaGenerator(SqliteQuotingMixin, BaseSchemaGenerator):
    DIALECT = 'sqlite'

    @classmethod
    def _get_escape_translation_table(cls) -> list[str]:
        pass

    def _table_comment_generator(self, table: str, comment: str) -> str:
        pass

    def _column_comment_generator(self, table: str, column: str, comment: str) -> str:
        pass

    def _column_default_generator(self, table: str, column: str, default: Any) -> str:
        pass

    def _escape_default_value(self, default: Any):
        pass