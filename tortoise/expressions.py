from __future__ import annotations
import operator
from dataclasses import dataclass
from dataclasses import field as dataclass_field
from enum import Enum
from typing import TYPE_CHECKING, Any, cast
from pypika_tortoise import Case as PypikaCase
from pypika_tortoise import Field as PypikaField
from pypika_tortoise import SqlContext, Table
from pypika_tortoise.functions import AggregateFunction, DistinctOptionFunction
from pypika_tortoise.terms import ArithmeticExpression, Criterion, Term, ValueWrapper
from pypika_tortoise.terms import Function as PypikaFunction
from pypika_tortoise.utils import format_alias_sql
from tortoise.exceptions import FieldError, OperationalError
from tortoise.fields.base import Field
from tortoise.fields.data import JSONField
from tortoise.fields.relational import RelationalField
from tortoise.filters import FilterInfoDict
from tortoise.query_utils import QueryModifier, TableCriterionTuple, get_joins_for_related_field, resolve_field_json_path, resolve_nested_field
if TYPE_CHECKING:
    from pypika_tortoise.queries import Selectable
    from tortoise.models import Model
    from tortoise.queryset import AwaitableQuery

@dataclass(frozen=True)
class ResolveContext:
    model: type[Model]
    table: Table
    annotations: dict[str, Any]
    custom_filters: dict[str, FilterInfoDict]

@dataclass
class ResolveResult:
    term: Term
    joins: list[TableCriterionTuple] = dataclass_field(default_factory=list)
    output_field: Field | None = None

class Expression:
    """
    Parent class for expressions
    """

    def resolve(self, resolve_context: ResolveContext) -> ResolveResult:
        pass

class Value(Expression):
    """
    Wrapper for a value that should be used as a term in a query.
    """

    def __init__(self, value: Any) -> None:
        self.value = value

    def resolve(self, resolve_context: ResolveContext) -> ResolveResult:
        pass

class Connector(Enum):
    add = 'add'
    sub = 'sub'
    mul = 'mul'
    div = 'truediv'
    pow = 'pow'
    mod = 'mod'

class CombinedExpression(Expression):

    def __init__(self, left: Expression, connector: Connector, right: Any) -> None:
        self.left = left
        self.connector = connector
        self.right = right if isinstance(right, Expression) else Value(right)

    def resolve(self, resolve_context: ResolveContext) -> ResolveResult:
        pass

class F(Expression):
    """
    F() can be used to reference a model field, field of a related model, annotation or
    an attribute of a JSON field. It can be used in the following ways:

    - as a field reference, e.g. F("id")
    - as a related field reference, e.g. F("related_field__field") will return the value of the field
    of the related model.
    - as a JSON field reference, e.g. F("json_field__attribute") will return the value of the "attribute"
    property of the JSON field value. The reference can be nested, e.g. F("json_field__attribute__subattribute")
    - as a JSON field array element reference, e.g. F("json_field__0") will return the first element of the array.

    :param name: The name of the field to reference.
    """

    def __init__(self, name: str) -> None:
        self.name = name

    def resolve(self, resolve_context: ResolveContext) -> ResolveResult:
        pass

    def _combine(self, other: Any, connector: Connector, right_hand: bool) -> CombinedExpression:
        pass

    def __neg__(self) -> CombinedExpression:
        return self._combine(-1, Connector.mul, False)

    def __add__(self, other) -> CombinedExpression:
        return self._combine(other, Connector.add, False)

    def __sub__(self, other) -> CombinedExpression:
        return self._combine(other, Connector.sub, False)

    def __mul__(self, other) -> CombinedExpression:
        return self._combine(other, Connector.mul, False)

    def __truediv__(self, other) -> CombinedExpression:
        return self._combine(other, Connector.div, False)

    def __mod__(self, other) -> CombinedExpression:
        return self._combine(other, Connector.mod, False)

    def __pow__(self, other) -> CombinedExpression:
        return self._combine(other, Connector.pow, False)

    def __radd__(self, other) -> CombinedExpression:
        return self._combine(other, Connector.add, True)

    def __rsub__(self, other) -> CombinedExpression:
        return self._combine(other, Connector.sub, True)

    def __rmul__(self, other) -> CombinedExpression:
        return self._combine(other, Connector.mul, True)

    def __rtruediv__(self, other) -> CombinedExpression:
        return self._combine(other, Connector.div, True)

    def __rmod__(self, other) -> CombinedExpression:
        return self._combine(other, Connector.mod, True)

    def __rpow__(self, other) -> CombinedExpression:
        return self._combine(other, Connector.pow, True)

class Subquery(Term):

    def __init__(self, query: AwaitableQuery) -> None:
        super().__init__()
        self.query = query

    def get_sql(self, ctx: SqlContext) -> str:
        pass

    def as_(self, alias: str) -> Selectable:
        pass

class RawSQL(Term):

    def __init__(self, sql: str) -> None:
        super().__init__()
        self.sql = sql

    def get_sql(self, ctx: SqlContext) -> str:
        pass

class Q:
    """
    Q Expression container.
    Q Expressions are a useful tool to compose a query from many small parts.

    :param join_type: Is the join an AND or OR join type?
    :param args: Inner ``Q`` expressions that you want to wrap.
    :param kwargs: Filter statements that this Q object should encapsulate.
    """
    __slots__ = ('children', 'filters', 'join_type', '_is_negated')
    AND = 'AND'
    OR = 'OR'

    def __init__(self, *args: Q, join_type: str=AND, **kwargs: Any) -> None:
        if args and kwargs:
            newarg = Q(join_type=join_type, **kwargs)
            args = (newarg,) + args
            kwargs = {}
        if not all((isinstance(node, Q) for node in args)):
            raise OperationalError('All ordered arguments must be Q nodes')
        self.children: tuple[Q, ...] = args
        self.filters: dict[str, FilterInfoDict] = kwargs
        if join_type not in {self.AND, self.OR}:
            raise OperationalError('join_type must be AND or OR')
        self.join_type = join_type
        self._is_negated = False

    def __and__(self, other: Q) -> Q:
        """
        Returns a binary AND of Q objects, use ``AND`` operator.

        :raises OperationalError: AND operation requires a Q node
        """
        if not isinstance(other, Q):
            raise OperationalError('AND operation requires a Q node')
        return Q(self, other, join_type=self.AND)

    def __or__(self, other: Q) -> Q:
        """
        Returns a binary OR of Q objects, use ``OR`` operator.

        :raises OperationalError: OR operation requires a Q node
        """
        if not isinstance(other, Q):
            raise OperationalError('OR operation requires a Q node')
        return Q(self, other, join_type=self.OR)

    def __invert__(self) -> Q:
        """
        Returns a negated instance of the Q object, use ``~`` operator.
        """
        q = Q(*self.children, join_type=self.join_type, **self.filters)
        q.negate()
        return q

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Q):
            return False
        return self.children == other.children and self.join_type == other.join_type and (self.filters == other.filters)

    def negate(self) -> None:
        """
        Negates the current Q object. (mutation)
        """
        pass

    def _resolve_nested_filter(self, resolve_context: ResolveContext, key: str, value: Any, table: Table) -> QueryModifier:
        pass

    def _resolve_custom_kwarg(self, resolve_context: ResolveContext, key: str, value: Any, table: Table) -> QueryModifier:
        pass

    def _process_filter_kwarg(self, model: type[Model], key: str, value: Any, table: Table) -> tuple[Criterion, tuple[Table, Criterion] | None]:
        pass

    def _resolve_regular_kwarg(self, resolve_context: ResolveContext, key: str, value: Any, table: Table) -> QueryModifier:
        pass

    def _get_actual_filter_params(self, resolve_context: ResolveContext, key: str, value: Table | FilterInfoDict) -> tuple[str, Any]:
        pass

    def _resolve_kwargs(self, resolve_context: ResolveContext) -> QueryModifier:
        pass

    def _resolve_children(self, resolve_context: ResolveContext) -> QueryModifier:
        pass

    def resolve(self, resolve_context: ResolveContext) -> QueryModifier:
        """
        Resolves the logical Q chain into the parts of a SQL statement.

        :param model: The Model this Q Expression should be resolved on.
        :param table: ``pypika_tortoise.Table`` to keep track of the virtual SQL table
            (to allow self referential joins)
        """
        pass

class Function(Expression):
    """
    Function/Aggregate base.

    :param field: Field name
    :param default_values: Extra parameters to the function.

    .. attribute:: database_func
        :annotation: pypika_tortoise.terms.Function

        The pypika function this represents.

    .. attribute:: populate_field_object
        :annotation: bool = False

        Enable populate_field_object where we want to try and preserve the field type.
    """
    __slots__ = ('field', 'field_object', 'default_values')
    database_func: type[PypikaFunction] = PypikaFunction
    populate_field_object = False

    def __init__(self, field: str | F | CombinedExpression | Function | Term, *default_values: Any) -> None:
        self.field = field
        self.field_object: Field | None = None
        self.default_values = default_values

    def _get_function_field(self, field: Term | str, *default_values) -> PypikaFunction:
        pass

    def _resolve_nested_field(self, resolve_context: ResolveContext, field: str) -> ResolveResult:
        pass

    def _resolve_argument(self, resolve_context: ResolveContext, value: Any, *, treat_str_as_field: bool) -> ResolveResult:
        pass

    def resolve(self, resolve_context: ResolveContext) -> ResolveResult:
        """
        Used to resolve the Function statement for SQL generation.

        :param model: Model the function is applied on to.
        :param table: ``pypika_tortoise.Table`` to keep track of the virtual SQL table
            (to allow self referential joins)
        :return: Dict with keys ``"joins"`` and ``"fields"``
        """
        pass

class Aggregate(Function):
    """
    Base for SQL Aggregates.

    :param field: Field name
    :param default_values: Extra parameters to the function.
    :param distinct: Flag for aggregate with distinction
    """
    database_func: type[AggregateFunction] = DistinctOptionFunction

    def __init__(self, field: str | F | CombinedExpression, *default_values: Any, distinct: bool=False, _filter: Q | None=None) -> None:
        super().__init__(field, *default_values)
        self.distinct = distinct
        self.filter = _filter

    def _get_function_field(self, field: ArithmeticExpression | PypikaField | str, *default_values) -> DistinctOptionFunction:
        pass

    def _resolve_nested_field(self, resolve_context: ResolveContext, field: str) -> ResolveResult:
        pass

class _WhenThen(Term):
    """This is not a real term, but a helper to store the when and then terms."""

    def __init__(self, when: Term, then: Term) -> None:
        self.when = when
        self.then = then

class When(Expression):
    """
    When expression.

    :param args: Q objects
    :param kwargs: keyword criterion like filter
    :param then: value for criterion
    :param negate: false (default)
    """

    def __init__(self, *args: Q, then: str | F | CombinedExpression | Function, negate: bool=False, **kwargs: Any) -> None:
        self.args = args
        self.then = then
        self.negate = negate
        self.kwargs = kwargs

    def _resolve_q_objects(self) -> list[Q]:
        pass

    def resolve(self, resolve_context: ResolveContext) -> ResolveResult:
        pass

class Case(Expression):
    """
    Case expression.

    :param args: When objects
    :param default: value for 'CASE WHEN ... THEN ... ELSE <default> END'
    """

    def __init__(self, *args: When, default: str | F | CombinedExpression | Function | None=None) -> None:
        self.args = args
        self.default = default

    def resolve(self, resolve_context: ResolveContext) -> ResolveResult:
        pass