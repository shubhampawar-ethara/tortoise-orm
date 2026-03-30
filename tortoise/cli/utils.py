from __future__ import annotations
import importlib
import importlib.util
import os
import sys
from collections.abc import Iterable
from pathlib import Path
from types import ModuleType
from typing import Any
from tortoise.config import TortoiseConfig
from tortoise.exceptions import ConfigurationError
if sys.version_info >= (3, 11):
    import tomllib
else:
    import tomlkit as tomllib

class CLIError(Exception):
    pass

class CLIUsageError(CLIError):
    pass

def tortoise_orm_config(file: str='pyproject.toml') -> str:
    """
    Get tortoise orm config from env or pyproject.toml.

    :param file: toml file that contains tool.tortoise settings
    :return: module path and var name that stores the tortoise config
    """
    pass

def get_tortoise_config(config: str) -> TortoiseConfig:
    """
    Get tortoise config from module path with validation.

    :param config: module path + var name, e.g. "settings.TORTOISE_ORM"
    :raises CLIUsageError: If config path is invalid (missing variable name)
    :raises CLIError: If module can't be imported, variable doesn't exist, or config is invalid
    :return: TortoiseConfig instance (converts dict configs automatically)
    """
    pass

def _first_models_module(models: Iterable[ModuleType | str] | str | None) -> str | None:
    pass

def infer_migrations_module(models: Iterable[ModuleType | str] | str | None) -> str | None:
    pass

def normalize_apps_config(apps_config: dict[str, dict[str, Any]]) -> dict[str, dict[str, Any]]:
    pass