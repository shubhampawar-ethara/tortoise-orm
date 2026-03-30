from __future__ import annotations
import urllib.parse as urlparse
import uuid
from collections.abc import Iterable
from types import ModuleType
from typing import Any
from tortoise.exceptions import ConfigurationError
urlparse.uses_netloc.append('postgres')
urlparse.uses_netloc.append('asyncpg')
urlparse.uses_netloc.append('psycopg')
urlparse.uses_netloc.append('sqlite')
urlparse.uses_netloc.append('mysql')
urlparse.uses_netloc.append('oracle')
urlparse.uses_netloc.append('mssql')
DB_LOOKUP: dict[str, dict[str, Any]] = {'psycopg': {'engine': 'tortoise.backends.psycopg', 'vmap': {'path': 'database', 'hostname': 'host', 'port': 'port', 'username': 'user', 'password': 'password'}, 'defaults': {'port': 5432}, 'cast': {'min_size': int, 'max_size': int, 'max_queries': int, 'max_inactive_connection_lifetime': float, 'timeout': int, 'statement_cache_size': int, 'max_cached_statement_lifetime': int, 'max_cacheable_statement_size': int, 'ssl': bool}}, 'asyncpg': {'engine': 'tortoise.backends.asyncpg', 'vmap': {'path': 'database', 'hostname': 'host', 'port': 'port', 'username': 'user', 'password': 'password'}, 'defaults': {'port': 5432}, 'cast': {'min_size': int, 'max_size': int, 'max_queries': int, 'max_inactive_connection_lifetime': float, 'timeout': int, 'statement_cache_size': int, 'max_cached_statement_lifetime': int, 'max_cacheable_statement_size': int, 'ssl': bool}}, 'sqlite': {'engine': 'tortoise.backends.sqlite', 'skip_first_char': False, 'vmap': {'path': 'file_path'}, 'defaults': {'journal_mode': 'WAL', 'journal_size_limit': 16384}, 'cast': {'journal_size_limit': int, 'install_regexp_functions': bool}}, 'mysql': {'engine': 'tortoise.backends.mysql', 'vmap': {'path': 'database', 'hostname': 'host', 'port': 'port', 'username': 'user', 'password': 'password'}, 'defaults': {'port': 3306, 'charset': 'utf8mb4', 'sql_mode': 'STRICT_TRANS_TABLES'}, 'cast': {'minsize': int, 'maxsize': int, 'connect_timeout': float, 'echo': bool, 'use_unicode': bool, 'pool_recycle': int, 'ssl': bool}}, 'mssql': {'engine': 'tortoise.backends.mssql', 'vmap': {'path': 'database', 'hostname': 'host', 'port': 'port', 'username': 'user', 'password': 'password'}, 'defaults': {'port': 1433}, 'cast': {'minsize': int, 'maxsize': int, 'echo': bool, 'pool_recycle': int}}, 'oracle': {'engine': 'tortoise.backends.oracle', 'vmap': {'path': 'database', 'hostname': 'host', 'port': 'port', 'username': 'user', 'password': 'password'}, 'defaults': {'port': 1521}, 'cast': {'minsize': int, 'maxsize': int, 'echo': bool, 'pool_recycle': int}}}
DB_LOOKUP['postgres'] = DB_LOOKUP['asyncpg']

def _quote_url_userinfo(db_url: str) -> str:
    """Encode characters in the userinfo section that break urlparse.

    Specifically, '[' and ']' cause urlparse to fail with a ValueError because
    it interprets them as IPv6 address brackets. This encodes only those characters,
    leaving everything else (including '%') untouched.
    """
    pass

def expand_db_url(db_url: str, testing: bool=False) -> dict:
    pass

def generate_config(db_url: str, app_modules: dict[str, Iterable[str | ModuleType]], connection_label: str | None=None, testing: bool=False) -> dict:
    pass