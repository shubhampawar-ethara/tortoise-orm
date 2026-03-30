from __future__ import annotations
from collections.abc import Callable
from typing import TYPE_CHECKING, Any, get_type_hints
if TYPE_CHECKING:
    from tortoise.models import Model

def get_annotations(cls: type[Model], method: Callable | None=None) -> dict[str, Any]:
    """
    Get all annotations including base classes.

    Builds a namespace from the Tortoise apps registry so that forward references
    (string annotations) to models defined in other files can be resolved by
    :func:`typing.get_type_hints`.

    :param cls: The model class we need annotations from
    :param method: If specified, we try to get the annotations for the callable
    :return: The list of annotations
    """
    pass