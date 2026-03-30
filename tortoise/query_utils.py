from __future__ import annotations
import operator
from collections.abc import Callable, Sequence
from copy import copy
from typing import TYPE_CHECKING, Any, cast
from pypika_tortoise import Table
from pypika_tortoise.terms import Criterion, JSONAttributeCriterion, Term
from tortoise.exceptions import FieldError, OperationalError
from tortoise.fields.base import Field
from tortoise.fields.relational import BackwardFKRelation, ForeignKeyFieldInstance, ManyToManyFieldInstance, RelationalField
if TYPE_CHECKING:
    from tortoise.models import Model
    from tortoise.queryset import QuerySet
TableCriterionTuple = tuple[Table, Criterion]

def get_joins_for_related_field(table: Table, related_field: RelationalField, related_field_name: str) -> list[TableCriterionTuple]:
    pass

def expand_lookup_expression(root_model: type[Model], lookup_expression: str) -> Sequence[Field]:
    pass

def resolve_nested_field(model: type[Model], table: Table, field: str) -> tuple[Term, list[TableCriterionTuple], Field | None]:
    """
    Resolves a nested field string like events__participants__name and
    returns the pypika term, required joins and the Field that can be used for
    converting the value.
    """
    pass

class EmptyCriterion(Criterion):

    def __or__(self, other: Criterion) -> Criterion:
        return other

    def __and__(self, other: Criterion) -> Criterion:
        return other

    def __bool__(self) -> bool:
        return False

def _and(left: Criterion, right: Criterion) -> Criterion:
    pass

def _or(left: Criterion, right: Criterion) -> Criterion:
    pass

class QueryModifier:
    """
    Internal structure used to generate SQL Queries.
    """

    def __init__(self, where_criterion: Criterion | None=None, joins: list[TableCriterionTuple] | None=None, having_criterion: Criterion | None=None) -> None:
        self.where_criterion: Criterion = where_criterion or EmptyCriterion()
        self.joins = joins or []
        self.having_criterion: Criterion = having_criterion or EmptyCriterion()

    def __and__(self, other: QueryModifier) -> QueryModifier:
        return self.__class__(where_criterion=_and(self.where_criterion, other.where_criterion), joins=self.joins + other.joins, having_criterion=_and(self.having_criterion, other.having_criterion))

    def _and_criterion(self) -> Criterion:
        pass

    def __or__(self, other: QueryModifier) -> QueryModifier:
        where_criterion = having_criterion = None
        if self.having_criterion or other.having_criterion:
            having_criterion = _or(self._and_criterion(), other._and_criterion())
        else:
            where_criterion = self.where_criterion | other.where_criterion if self.where_criterion and other.where_criterion else self.where_criterion or other.where_criterion
        return self.__class__(where_criterion, self.joins + other.joins, having_criterion)

    def __invert__(self) -> QueryModifier:
        where_criterion = having_criterion = None
        if self.having_criterion:
            having_criterion = (self.where_criterion & self.having_criterion).negate()
        elif self.where_criterion:
            where_criterion = self.where_criterion.negate()
        return self.__class__(where_criterion, self.joins, having_criterion)

class Prefetch:
    """
    Prefetcher container. One would directly use this when wanting to attach a custom QuerySet
    for specialised prefetching.

    :param relation: Related field name.
    :param queryset: Custom QuerySet to use for prefetching.
    :param to_attr: Sets the result of the prefetch operation to a custom attribute.
    """
    __slots__ = ('relation', 'queryset', 'to_attr')

    def __init__(self, relation: str, queryset: QuerySet, to_attr: str | None=None) -> None:
        self.to_attr = to_attr
        self.relation = relation
        self.queryset = queryset
        self.queryset.query = copy(self.queryset.model._meta.basequery)

    def resolve_for_queryset(self, queryset: QuerySet) -> None:
        """
        Called internally to generate prefetching query.

        :param queryset: Custom QuerySet to use for prefetching.
        :raises OperationalError: If field does not exist in model.
        """
        pass

def get_json_filter_operator(value: dict[str, Any], operator_keywords: dict[str, Callable[..., Criterion]]) -> tuple[list[str | int], Any, Callable[..., Criterion]]:
    """
    Extracts the key parts, filter value and operator from a JSON filter dictionary.
    """
    pass

def resolve_field_json_path(field_term: Term, key_parts: list[str | int]) -> Term:
    """
    Resolves a JSON path from a list of key parts, e.g. converting
    (field, ['a', 'b', 'c']) to field->'a'->'b'->>'c'. Returns a pypika Term.
    """
    pass