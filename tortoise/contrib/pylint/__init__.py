"""
Tortoise PyLint plugin
"""
from __future__ import annotations
from collections.abc import Iterator
from typing import TYPE_CHECKING, Any
from astroid import MANAGER, inference_tip, nodes
from astroid.exceptions import AstroidError
from astroid.nodes import AnnAssign, Assign, ClassDef
if TYPE_CHECKING:
    from pylint.lint import PyLinter
MODELS: dict[str, ClassDef] = {}
FUTURE_RELATIONS: dict[str, list] = {}

def register(linter: PyLinter) -> None:
    """
    Reset state every time this is called, since we now get new AST to transform.
    """
    pass

def is_model(cls: ClassDef) -> bool:
    """
    Guard to apply this transform to Models only
    """
    pass

def transform_model(cls: ClassDef) -> None:
    """
    Anything that uses the ModelMeta needs _meta and id.
    Also keep track of relationships and make them in the related model class.
    """
    pass

def is_model_field(cls: ClassDef) -> bool:
    """
    Guard to apply this transform to Model Fields only
    """
    pass

def apply_type_shim(cls: ClassDef, _context: Any=None) -> Iterator[ClassDef]:
    """
    Morphs model fields to representative type
    """
    pass
MANAGER.register_transform(nodes.ClassDef, inference_tip(apply_type_shim), is_model_field)
MANAGER.register_transform(nodes.ClassDef, transform_model, is_model)