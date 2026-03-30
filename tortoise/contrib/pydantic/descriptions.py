from __future__ import annotations
import dataclasses
import sys
from collections.abc import Callable
from typing import TYPE_CHECKING, Any
if sys.version_info >= (3, 11):
    from typing import Self
else:
    from typing_extensions import Self
from pydantic import ConfigDict
from tortoise.fields import Field
if TYPE_CHECKING:
    from tortoise.models import Model

@dataclasses.dataclass
class ModelDescription:
    pk_field: Field
    data_fields: list[Field] = dataclasses.field(default_factory=list)
    fk_fields: list[Field] = dataclasses.field(default_factory=list)
    backward_fk_fields: list[Field] = dataclasses.field(default_factory=list)
    o2o_fields: list[Field] = dataclasses.field(default_factory=list)
    backward_o2o_fields: list[Field] = dataclasses.field(default_factory=list)
    m2m_fields: list[Field] = dataclasses.field(default_factory=list)

    @classmethod
    def from_model(cls, model: type[Model]) -> Self:
        pass

@dataclasses.dataclass
class ComputedFieldDescription:
    function: Callable[..., Any]
    description: str | None

@dataclasses.dataclass
class PydanticMetaData:
    include: tuple[str, ...] = ()
    exclude: tuple[str, ...] = dataclasses.field(default_factory=lambda: ('Meta',))
    computed: tuple[str, ...] = dataclasses.field(default_factory=tuple)
    backward_relations: bool = True
    max_recursion: int = 3
    allow_cycles: bool = False
    exclude_raw_fields: bool = True
    sort_alphabetically: bool = False
    model_config: ConfigDict | None = None

    @classmethod
    def from_pydantic_meta(cls, old_pydantic_meta: Any) -> Self:
        pass

    def construct_pydantic_meta(self, meta_override: type) -> PydanticMetaData:
        pass

    def finalize_meta(self, exclude: tuple[str, ...]=(), include: tuple[str, ...]=(), computed: tuple[str, ...]=(), allow_cycles: bool | None=None, sort_alphabetically: bool | None=None, model_config: ConfigDict | None=None) -> PydanticMetaData:
        pass