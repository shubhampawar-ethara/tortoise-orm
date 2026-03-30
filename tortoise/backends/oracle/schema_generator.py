from __future__ import annotations
from collections.abc import Sequence
from typing import TYPE_CHECKING, Any
from tortoise.backends.base.schema_generator import BaseSchemaGenerator
from tortoise.converters import encoders
from tortoise.fields import CASCADE, SET_NULL
if TYPE_CHECKING:
    from tortoise.backends.oracle import OracleClient
    from tortoise.models import Model

class OracleSchemaGenerator(BaseSchemaGenerator):
    DIALECT = 'oracle'
    TABLE_CREATE_TEMPLATE = 'CREATE TABLE {table_name} ({fields}){extra};'
    FIELD_TEMPLATE = '"{name}" {type}{default}{nullable}{unique}{primary}'
    TABLE_COMMENT_TEMPLATE = "COMMENT ON TABLE {table} IS '{comment}';"
    COLUMN_COMMENT_TEMPLATE = 'COMMENT ON COLUMN {table}."{column}" IS \'{comment}\';'
    INDEX_CREATE_TEMPLATE = 'CREATE INDEX "{index_name}" ON {table_name} ({fields});'
    GENERATED_PK_TEMPLATE = '"{field_name}" {generated_sql}'
    FK_TEMPLATE = '{constraint}FOREIGN KEY ("{db_column}") REFERENCES {table} ("{field}") ON DELETE {on_delete}'
    M2M_TABLE_TEMPLATE = 'CREATE TABLE {table_name} (\n    "{backward_key}" {backward_type} NOT NULL,\n    "{forward_key}" {forward_type} NOT NULL,\n    {backward_fk},\n    {forward_fk}\n){extra};'

    def __init__(self, client: OracleClient) -> None:
        super().__init__(client)
        self._field_indexes: list[str] = []
        self._foreign_keys: list[str] = []
        self.comments_array: list[str] = []

    @classmethod
    def _get_escape_translation_table(cls) -> list[str]:
        pass

    def _table_comment_generator(self, table: str, comment: str) -> str:
        pass

    def _column_comment_generator(self, table: str, column: str, comment: str) -> str:
        pass

    def _post_table_hook(self) -> str:
        pass

    def _column_default_generator(self, table: str, column: str, default: Any) -> str:
        pass

    def _escape_default_value(self, default: Any):
        pass

    def _get_index_sql(self, model: type[Model], field_names: Sequence[str], safe: bool, index_name: str | None=None, index_type: str | None=None, extra: str | None=None) -> str:
        pass

    def _get_table_sql(self, model: type[Model], safe: bool=True) -> dict:
        pass

    def _create_fk_string(self, constraint_name: str, db_column: str, table: str, field: str, on_delete: str, comment: str) -> str:
        pass

    def _get_inner_statements(self) -> list[str]:
        pass