from __future__ import annotations
import operator
import sys
from collections.abc import Callable, Iterable, Sequence
from functools import partial
from typing import TYPE_CHECKING, Any, TypedDict
from pypika_tortoise import SqlContext, Table
from pypika_tortoise.enums import DatePart, Matching, SqlTypes
from pypika_tortoise.functions import Cast, Extract, Upper
from pypika_tortoise.terms import Array, BasicCriterion, Criterion, Equality, Term, ValueWrapper
from tortoise.contrib.postgres.fields import ArrayField, TSVectorField
from tortoise.fields import Field, JSONField
from tortoise.fields.relational import BackwardFKRelation, ManyToManyFieldInstance
if sys.version_info >= (3, 11):
    from typing import NotRequired
else:
    from typing_extensions import NotRequired
if TYPE_CHECKING:
    from tortoise.models import Model

class Like(BasicCriterion):
    """
    A Like that supports an ESCAPE clause

    :param left: The left side of the LIKE expression (field/term).
    :param right: The right side of the LIKE expression (pattern/value).
    :param alias: Optional alias for the column.
    :param escape: The escape clause to use. Defaults to " ESCAPE '\\'".
    """

    def __init__(self, left, right, alias=None, escape=" ESCAPE '\\'") -> None:
        super().__init__(Matching.like, left, right, alias=alias)
        self.escape = escape

    def get_sql(self, ctx: SqlContext):
        pass

def escape_like(val: str) -> str:
    pass

def list_encoder(values: Iterable[Any], instance: Model, field: Field) -> list:
    """Encodes an iterable of a given field into a database-compatible format."""
    pass

def related_list_encoder(values: Iterable[Any], instance: Model, field: Field) -> list:
    pass

def bool_encoder(value: Any, instance: Model, field: Field) -> bool:
    pass

def string_encoder(value: Any, instance: Model, field: Field) -> str:
    pass

def int_encoder(value: Any, instance: Model, field: Field) -> int:
    pass

def json_encoder(value: Any, instance: Model, field: Field) -> dict:
    pass

def array_encoder(value: Any | Sequence[Any], instance: Model, field: Field) -> Any:
    pass

def is_in(field: Term, value: Any) -> Criterion:
    pass

def not_in(field: Term, value: Any) -> Criterion:
    pass

def between_and(field: Term, value: tuple[Any, Any]) -> Criterion:
    pass

def not_equal(field: Term, value: Any) -> Criterion:
    pass

def is_null(field: Term, value: Any) -> Criterion:
    pass

def not_null(field: Term, value: Any) -> Criterion:
    pass

def contains(field: Term, value: str) -> Criterion:
    pass

def search(field: Term, value: str) -> Any:
    pass

def posix_regex(field: Term, value: str) -> Any:
    pass

def insensitive_posix_regex(field: Term, value: str):
    pass

def starts_with(field: Term, value: str) -> Criterion:
    pass

def ends_with(field: Term, value: str) -> Criterion:
    pass

def insensitive_exact(field: Term, value: str) -> Criterion:
    pass

def insensitive_contains(field: Term, value: str) -> Criterion:
    pass

def insensitive_starts_with(field: Term, value: str) -> Criterion:
    pass

def insensitive_ends_with(field: Term, value: str) -> Criterion:
    pass

def extract_year_equal(field: Term, value: int) -> Criterion:
    pass

def extract_quarter_equal(field: Term, value: int) -> Criterion:
    pass

def extract_month_equal(field: Term, value: int) -> Criterion:
    pass

def extract_week_equal(field: Term, value: int) -> Criterion:
    pass

def extract_day_equal(field: Term, value: int) -> Criterion:
    pass

def extract_hour_equal(field: Term, value: int) -> Criterion:
    pass

def extract_minute_equal(field: Term, value: int) -> Criterion:
    pass

def extract_second_equal(field: Term, value: int) -> Criterion:
    pass

def extract_microsecond_equal(field: Term, value: int) -> Criterion:
    pass

def json_contains(field: Term, value: str) -> Criterion:
    pass

def json_contained_by(field: Term, value: str) -> Criterion:
    pass

def json_filter(field: Term, value: dict) -> Criterion:
    pass

def array_contains(field: Term, value: Any | Sequence[Any]) -> Criterion:
    pass

def array_contained_by(field: Term, value: Any | Sequence[Any]) -> Criterion:
    pass

def array_overlap(field: Term, value: Any | Sequence[Any]) -> Criterion:
    pass

def array_length(field: Term, value: int) -> Criterion:
    pass

class FilterInfoDict(TypedDict):
    field: str
    operator: Callable
    backward_key: NotRequired[str]
    table: NotRequired[Table]
    value_encoder: NotRequired[Callable]
    source_field: NotRequired[str]
    is_tsvector: NotRequired[bool]

def get_m2m_filters(field_name: str, field: ManyToManyFieldInstance) -> dict[str, FilterInfoDict]:
    pass

def get_backward_fk_filters(field_name: str, field: BackwardFKRelation) -> dict[str, FilterInfoDict]:
    pass

def get_json_filter(field_name: str, source_field: str) -> dict[str, FilterInfoDict]:
    pass

def get_array_filter(field_name: str, source_field: str, field: ArrayField) -> dict[str, FilterInfoDict]:
    pass

def get_filters_for_field(field_name: str, field: Field | None, source_field: str) -> dict[str, FilterInfoDict]:
    pass