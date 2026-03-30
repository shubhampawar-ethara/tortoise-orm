from __future__ import annotations
from collections.abc import Iterable, Sequence
from itertools import chain
from pypika_tortoise.enums import Comparator
from pypika_tortoise.terms import BasicCriterion, Term, ValueWrapper
from pypika_tortoise.terms import Function as PypikaFunction
from tortoise.contrib.postgres.fields import TSVectorField
from tortoise.contrib.postgres.functions import PlainToTsQuery, ToTsVector
from tortoise.expressions import Expression, F, ResolveContext, ResolveResult, Value
from tortoise.fields import FloatField, TextField
from tortoise.query_utils import TableCriterionTuple
ScalarValue = str | int | float | bool
VectorInput = Expression | Term | str
QueryInput = Expression | Term | str
ConfigInput = Expression | Term | str
WeightInput = Expression | Term | str
RankWeightInput = Expression | Term | Sequence[float] | Sequence[int] | str
NormalizationInput = Expression | Term | int
HeadlineExpressionInput = Expression | Term | str
HeadlineOptionValue = str | int | bool

class Comp(Comparator):
    search = ' @@ '

class SearchCriterion(BasicCriterion):

    def __init__(self, field: Term, expr: Term | str, vectorize: bool=True) -> None:
        vector = ToTsVector(field) if vectorize else field
        query = expr if isinstance(expr, Term) else PlainToTsQuery(ValueWrapper(expr))
        super().__init__(Comp.search, vector, query)

class _TsInfixOperator(Term):

    def __init__(self, left: Term, operator: str, right: Term) -> None:
        super().__init__()
        self.left = left
        self.operator = operator
        self.right = right

    @property
    def is_aggregate(self) -> bool | None:
        pass

    def get_sql(self, ctx) -> str:
        pass

class _TsQueryInvert(Term):

    def __init__(self, term: Term) -> None:
        super().__init__()
        self.term = term

    @property
    def is_aggregate(self) -> bool | None:
        pass

    def get_sql(self, ctx) -> str:
        pass

def _merge_joins(*joins: Iterable[TableCriterionTuple]) -> list[TableCriterionTuple]:
    pass

def _resolve_expression(value: Expression | Term | ScalarValue | Sequence[float] | Sequence[int] | str | None, resolve_context: ResolveContext, *, treat_str_as_field: bool) -> ResolveResult:
    pass

class SearchVectorCombinable(Expression):

    def _combine(self, other: SearchVectorCombinable, reversed: bool) -> CombinedSearchVector:
        pass

    def __add__(self, other: SearchVectorCombinable) -> CombinedSearchVector:
        return self._combine(other, False)

    def __radd__(self, other: SearchVectorCombinable) -> CombinedSearchVector:
        return self._combine(other, True)

class SearchVector(SearchVectorCombinable, Expression):

    def __init__(self, *expressions: VectorInput, config: ConfigInput | None=None, weight: WeightInput | None=None):
        if not expressions:
            raise ValueError('SearchVector requires at least one expression.')
        self.expressions = expressions
        self.config = config
        self.weight = weight

    def resolve(self, resolve_context: ResolveContext) -> ResolveResult:
        pass

class CombinedSearchVector(SearchVectorCombinable, Expression):

    def __init__(self, left: SearchVectorCombinable, right: SearchVectorCombinable) -> None:
        self.left = left
        self.right = right

    def resolve(self, resolve_context: ResolveContext) -> ResolveResult:
        pass

class SearchQueryCombinable(Expression):

    def _combine(self, other: SearchQueryCombinable, operator: str, reversed: bool) -> CombinedSearchQuery:
        pass

    def __or__(self, other: SearchQueryCombinable) -> CombinedSearchQuery:
        return self._combine(other, ' || ', False)

    def __ror__(self, other: SearchQueryCombinable) -> CombinedSearchQuery:
        return self._combine(other, ' || ', True)

    def __and__(self, other: SearchQueryCombinable) -> CombinedSearchQuery:
        return self._combine(other, ' && ', False)

    def __rand__(self, other: SearchQueryCombinable) -> CombinedSearchQuery:
        return self._combine(other, ' && ', True)

class SearchQuery(SearchQueryCombinable, Expression):
    SEARCH_TYPES = {'plain': 'PLAINTO_TSQUERY', 'phrase': 'PHRASETO_TSQUERY', 'raw': 'TO_TSQUERY', 'websearch': 'WEBSEARCH_TO_TSQUERY'}

    def __init__(self, value: QueryInput, config: ConfigInput | None=None, search_type: str='plain', invert: bool=False) -> None:
        if isinstance(value, LexemeCombinable):
            search_type = 'raw'
        function = self.SEARCH_TYPES.get(search_type)
        if function is None:
            raise ValueError(f"Unknown search_type argument '{search_type}'.")
        self.function = function
        self.value = value
        self.config = config
        self.invert = invert

    def resolve(self, resolve_context: ResolveContext) -> ResolveResult:
        pass

    def __invert__(self) -> SearchQuery:
        return SearchQuery(self.value, config=self.config, search_type='raw' if isinstance(self.value, LexemeCombinable) else self._search_type, invert=not self.invert)

    @property
    def _search_type(self) -> str:
        pass

class CombinedSearchQuery(SearchQueryCombinable, Expression):

    def __init__(self, left: SearchQueryCombinable, operator: str, right: SearchQueryCombinable) -> None:
        self.left = left
        self.right = right
        self.operator = operator

    def resolve(self, resolve_context: ResolveContext) -> ResolveResult:
        pass

class SearchRank(Expression):

    def __init__(self, vector: VectorInput, query: QueryInput, weights: RankWeightInput | None=None, normalization: NormalizationInput | None=None, cover_density: bool=False) -> None:
        self.vector = vector
        self.query = query
        self.weights = weights
        self.normalization = normalization
        self.cover_density = cover_density

    def resolve(self, resolve_context: ResolveContext) -> ResolveResult:
        pass

def _format_headline_option_value(value: HeadlineOptionValue) -> str:
    pass

class SearchHeadline(Expression):

    def __init__(self, expression: HeadlineExpressionInput, query: QueryInput, config: ConfigInput | None=None, start_sel: str | None=None, stop_sel: str | None=None, max_words: int | None=None, min_words: int | None=None, short_word: int | None=None, highlight_all: bool | None=None, max_fragments: int | None=None, fragment_delimiter: str | None=None) -> None:
        self.expression = expression
        self.query = query
        self.config = config
        self.options = {'StartSel': start_sel, 'StopSel': stop_sel, 'MaxWords': max_words, 'MinWords': min_words, 'ShortWord': short_word, 'HighlightAll': highlight_all, 'MaxFragments': max_fragments, 'FragmentDelimiter': fragment_delimiter}

    def resolve(self, resolve_context: ResolveContext) -> ResolveResult:
        pass

class LexemeCombinable(Expression):

    def _combine(self, other: LexemeCombinable, operator: str, reversed: bool) -> CombinedLexeme:
        pass

    def __or__(self, other: LexemeCombinable) -> CombinedLexeme:
        return self._combine(other, ' | ', False)

    def __ror__(self, other: LexemeCombinable) -> CombinedLexeme:
        return self._combine(other, ' | ', True)

    def __and__(self, other: LexemeCombinable) -> CombinedLexeme:
        return self._combine(other, ' & ', False)

    def __rand__(self, other: LexemeCombinable) -> CombinedLexeme:
        return self._combine(other, ' & ', True)

    def _as_tsquery(self) -> str:
        pass

    def __invert__(self) -> LexemeCombinable:
        raise NotImplementedError

class Lexeme(LexemeCombinable, Expression):

    def __init__(self, value: str, invert: bool=False, prefix: bool=False, weight: str | None=None) -> None:
        if value == '':
            raise ValueError('Lexeme value cannot be empty.')
        if not isinstance(value, str):
            raise TypeError(f'Lexeme value must be a string, got {value.__class__.__name__}.')
        if weight is not None and weight.lower() not in {'a', 'b', 'c', 'd'}:
            raise ValueError(f"Weight must be one of 'A', 'B', 'C', and 'D', got {weight!r}.")
        self.value = value
        self.invert = invert
        self.prefix = prefix
        self.weight = weight

    def _as_tsquery(self) -> str:
        pass

    def resolve(self, resolve_context: ResolveContext) -> ResolveResult:
        pass

    def __invert__(self) -> Lexeme:
        return Lexeme(self.value, invert=not self.invert, prefix=self.prefix, weight=self.weight)

class CombinedLexeme(LexemeCombinable, Expression):

    def __init__(self, left: LexemeCombinable, operator: str, right: LexemeCombinable) -> None:
        self.left = left
        self.right = right
        self.operator = operator

    def _as_tsquery(self) -> str:
        pass

    def resolve(self, resolve_context: ResolveContext) -> ResolveResult:
        pass

    def __invert__(self) -> CombinedLexeme:
        operator = ' & ' if self.operator == ' | ' else ' | '
        return CombinedLexeme(~self.left, operator, ~self.right)