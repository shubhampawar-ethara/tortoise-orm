from enum import Enum
from pypika_tortoise.terms import BasicCriterion, Criterion, Function, Term

class PostgresArrayOperators(str, Enum):
    CONTAINS = '@>'
    CONTAINED_BY = '<@'
    OVERLAP = '&&'

def postgres_array_contains(field: Term, value: Term) -> Criterion:
    pass

def postgres_array_contained_by(field: Term, value: Term) -> Criterion:
    pass

def postgres_array_overlap(field: Term, value: Term) -> Criterion:
    pass

def postgres_array_length(field: Term, value: int) -> Criterion:
    """Returns a criterion that checks if array length equals the given value"""
    pass