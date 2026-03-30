from __future__ import annotations
from collections.abc import Sequence
from typing import TYPE_CHECKING, Any
from tortoise.backends.base.schema_generator import BaseSchemaGenerator
from tortoise.converters import encoders
from tortoise.schema_quoting import MySQLQuotingMixin
if TYPE_CHECKING:
    from tortoise.backends.mysql.client import MySQLClient
    from tortoise.models import Model

class MySQLSchemaGenerator(MySQLQuotingMixin, BaseSchemaGenerator):
    DIALECT = 'mysql'
    TABLE_CREATE_TEMPLATE = 'CREATE TABLE {exists}{table_name} ({fields}){extra}{comment};'
    INDEX_CREATE_TEMPLATE = '{index_type}KEY `{index_name}` ({fields}){extra}'
    UNIQUE_CONSTRAINT_CREATE_TEMPLATE = 'UNIQUE KEY `{index_name}` ({fields})'
    UNIQUE_INDEX_CREATE_TEMPLATE = UNIQUE_CONSTRAINT_CREATE_TEMPLATE
    FIELD_TEMPLATE = '`{name}` {type}{nullable}{unique}{primary}{comment}{default}'
    GENERATED_PK_TEMPLATE = '`{field_name}` {generated_sql}{comment}'
    FK_TEMPLATE = '{constraint}FOREIGN KEY (`{db_column}`) REFERENCES {table} (`{field}`) ON DELETE {on_delete}'
    M2M_TABLE_TEMPLATE = 'CREATE TABLE {exists}{table_name} (\n    `{backward_key}` {backward_type} NOT NULL,\n    `{forward_key}` {forward_type} NOT NULL,\n    {backward_fk},\n    {forward_fk}\n){extra}{comment};'

    def __init__(self, client: MySQLClient) -> None:
        super().__init__(client)
        self._field_indexes = []
        self._foreign_keys = []

    def _table_generate_extra(self, table: str) -> str:
        pass

    def _table_comment_generator(self, table: str, comment: str) -> str:
        pass

    def _column_comment_generator(self, table: str, column: str, comment: str) -> str:
        pass

    def _column_default_generator(self, table: str, column: str, default: Any) -> str:
        pass

    def _escape_default_value(self, default: Any):
        pass

    def _get_index_sql(self, model: type[Model], field_names: Sequence[str], safe: bool, index_name: str | None=None, index_type: str | None=None, extra: str | None=None) -> str:
        """Get index SQLs, but keep them for ourselves"""
        pass

    def _create_fk_string(self, constraint_name: str, db_column: str, table: str, field: str, on_delete: str, comment: str) -> str:
        pass

    def _get_inner_statements(self) -> list[str]:
        pass