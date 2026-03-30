from __future__ import annotations
from collections.abc import Sequence
from typing import TYPE_CHECKING, Any
from tortoise.backends.base.schema_generator import BaseSchemaGenerator
from tortoise.converters import encoders
from tortoise.models import Model
if TYPE_CHECKING:
    from .client import BasePostgresClient

class BasePostgresSchemaGenerator(BaseSchemaGenerator):
    DIALECT = 'postgres'
    INDEX_CREATE_TEMPLATE = 'CREATE INDEX {exists}"{index_name}" ON {table_name} {index_type}({fields}){extra};'
    UNIQUE_INDEX_CREATE_TEMPLATE = INDEX_CREATE_TEMPLATE.replace('INDEX', 'UNIQUE INDEX')
    TABLE_COMMENT_TEMPLATE = "COMMENT ON TABLE {table} IS '{comment}';"
    COLUMN_COMMENT_TEMPLATE = 'COMMENT ON COLUMN {table}."{column}" IS \'{comment}\';'
    GENERATED_PK_TEMPLATE = '"{field_name}" {generated_sql}'

    def __init__(self, client: BasePostgresClient) -> None:
        super().__init__(client)
        self.comments_array: list[str] = []

    def _get_schema_create_sql(self, schema: str, safe: bool) -> str:
        pass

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