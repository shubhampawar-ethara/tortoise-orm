from __future__ import annotations
import json
import operator
from typing import Any
from pypika_tortoise.functions import Cast
from pypika_tortoise.terms import Criterion, Term, ValueWrapper
from pypika_tortoise.terms import Function as PypikaFunction
from tortoise.filters import not_equal
from tortoise.query_utils import get_json_filter_operator

class JSONContains(PypikaFunction):

    def __init__(self, column_name: Term, target_list: Term) -> None:
        super().__init__('JSON_CONTAINS', column_name, target_list)

class JSONExtract(PypikaFunction):

    def __init__(self, column_name: Term, query_list: list[int | str | Term]) -> None:
        query = self.make_query(query_list)
        super().__init__('JSON_EXTRACT', column_name, query)

    @classmethod
    def serialize_value(cls, value: Any) -> str:
        pass

    def make_query(self, query_list: list[Term | int | str]) -> str:
        pass

def mysql_json_contains(field: Term, value: str) -> Criterion:
    pass

def mysql_json_contained_by(field: Term, value_str: str) -> JSONContains | None:
    pass

def _mysql_json_is_null(left: Term, is_null: bool) -> Criterion:
    pass

def _mysql_json_not_is_null(left: Term, is_null: bool) -> Criterion:
    pass
operator_keywords = {'not': not_equal, 'isnull': _mysql_json_is_null, 'not_isnull': _mysql_json_not_is_null}

def mysql_json_filter(field: Term, value: dict) -> Criterion:
    pass