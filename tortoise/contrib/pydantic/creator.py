from __future__ import annotations
import functools
import inspect
from base64 import b32encode
from collections.abc import Iterator, MutableMapping
from copy import copy
from enum import Enum, IntEnum
from hashlib import sha3_224
from typing import TYPE_CHECKING, Any, TypeAlias, cast
from pydantic import ConfigDict, computed_field, create_model
from pydantic import Field as PydanticField
from pydantic.fields import ComputedFieldInfo
from tortoise import BackwardFKRelation, BackwardOneToOneRelation, ForeignKeyFieldInstance, ManyToManyFieldInstance, OneToOneFieldInstance
from tortoise.contrib.pydantic.base import PydanticListModel, PydanticModel
from tortoise.contrib.pydantic.descriptions import ComputedFieldDescription, ModelDescription, PydanticMetaData
from tortoise.contrib.pydantic.utils import get_annotations
from tortoise.exceptions import NoValuesFetched
from tortoise.fields import Field, JSONField
from tortoise.fields.data import CharEnumFieldInstance, IntEnumFieldInstance
if TYPE_CHECKING:
    from tortoise.models import Model
StackEntry: TypeAlias = tuple['type[Model]', str, int]
PropertyValue: TypeAlias = 'tuple[type, Any] | Any'
_MODEL_INDEX: dict[str, type[PydanticModel]] = {}
'\nThe index works as follows:\n1. the hash is calculated from the following:\n    - the fully qualified name of the model\n    - the names of the contained fields\n    - the names of all relational fields and the corresponding names of the pydantic model.\n      This is because if the model is not yet fully initialized, the relational fields are not yet present.\n2. the hash does not take into account the resulting name of the model; this must be checked separately.\n3. the hash can only be calculated after a complete analysis of the given model.\n'

def _br_it(val: str) -> str:
    pass

def _cleandoc(obj: Any) -> str:
    pass

class FieldMap(MutableMapping[str, Field | ComputedFieldDescription]):

    def __init__(self, meta: PydanticMetaData, pk_field: Field | None=None) -> None:
        self._field_map: dict[str, Field | ComputedFieldDescription] = {}
        self.pk_raw_field = pk_field.model_field_name if pk_field is not None else ''
        if pk_field:
            self.pk_raw_field = pk_field.model_field_name
            self.field_map_update([pk_field], meta)
        self.computed_fields: dict[str, ComputedFieldDescription] = {}

    def __delitem__(self, __key: str) -> None:
        self._field_map.__delitem__(__key)

    def __getitem__(self, __key: str) -> Field | ComputedFieldDescription:
        return self._field_map.__getitem__(__key)

    def __len__(self) -> int:
        return self._field_map.__len__()

    def __iter__(self) -> Iterator[str]:
        return self._field_map.__iter__()

    def __setitem__(self, __key: str, __value: Field | ComputedFieldDescription) -> None:
        self._field_map.__setitem__(__key, __value)

    def sort_alphabetically(self) -> None:
        pass

    def sort_definition_order(self, cls: type[Model], computed: tuple[str, ...]) -> None:
        pass

    def field_map_update(self, fields: list[Field], meta: PydanticMetaData) -> None:
        pass

    def computed_field_map_update(self, computed: tuple[str, ...], cls: type[Model]) -> None:
        pass

def pydantic_queryset_creator(cls: type[Model], *, name: str | None=None, exclude: tuple[str, ...]=(), include: tuple[str, ...]=(), computed: tuple[str, ...]=(), allow_cycles: bool | None=None, sort_alphabetically: bool | None=None) -> type[PydanticListModel]:
    """
    Function to build a `Pydantic Model <https://docs.pydantic.dev/latest/concepts/models/>`__ list off Tortoise Model.

    :param cls: The Tortoise Model to put in a list.
    :param name: Specify a custom name explicitly, instead of a generated name.

        The list generated name is currently naive and merely adds a "s" to the end
        of the singular name.
    :param exclude: Extra fields to exclude from the provided model.
    :param include: Extra fields to include from the provided model.
    :param computed: Extra computed fields to include from the provided model.
    :param allow_cycles: Do we allow any cycles in the generated model?
        This is only useful for recursive/self-referential models.

        A value of ``False`` (the default) will prevent any and all backtracking.
    :param sort_alphabetically: Sort the parameters alphabetically instead of Field-definition order.

        The default order would be:

            * Field definition order +
            * order of reverse relations (as discovered) +
            * order of computed functions (as provided).
    """
    pass

class PydanticModelCreator:

    def __init__(self, cls: type[Model], name: str | None=None, exclude: tuple[str, ...] | None=None, include: tuple[str, ...] | None=None, computed: tuple[str, ...] | None=None, optional: tuple[str, ...] | None=None, allow_cycles: bool | None=None, sort_alphabetically: bool | None=None, exclude_readonly: bool=False, meta_override: type | None=None, model_config: ConfigDict | None=None, validators: dict[str, Any] | None=None, module: str=__name__, _stack: tuple[StackEntry, ...]=(), _as_submodel: bool=False) -> None:
        self._cls: type[Model] = cls
        self._stack: tuple[StackEntry, ...] = _stack
        self._is_default: bool = exclude is None and include is None and (computed is None) and (optional is None) and (sort_alphabetically is None) and (allow_cycles is None) and (meta_override is None) and (not exclude_readonly)
        if exclude is None:
            exclude = ()
        if include is None:
            include = ()
        if computed is None:
            computed = ()
        if optional is None:
            optional = ()
        if (meta := getattr(cls, 'PydanticMeta', None)):
            meta_from_class = PydanticMetaData.from_pydantic_meta(meta)
        else:
            meta_from_class = PydanticMetaData()
        if meta_override:
            meta_from_class = meta_from_class.construct_pydantic_meta(meta_override)
        self.meta = meta_from_class.finalize_meta(exclude=exclude, include=include, computed=computed, allow_cycles=allow_cycles, sort_alphabetically=sort_alphabetically, model_config=model_config)
        self._exclude_read_only: bool = exclude_readonly
        self._fqname = cls.__module__ + '.' + cls.__qualname__
        self._name: str
        self._title: str
        self.given_name = name
        self.__hash: str = ''
        self._as_submodel = _as_submodel
        self._annotations = get_annotations(cls)
        self._pconfig: ConfigDict
        self._properties: dict[str, PropertyValue] = dict()
        self._relational_fields_index: list[tuple[str, str]] = list()
        self._model_description: ModelDescription = ModelDescription.from_model(cls)
        self._field_map: FieldMap = self._initialize_field_map()
        self._construct_field_map()
        self._optional = optional
        self._validators = validators
        self._module = module
        self._stack = _stack

    @property
    def _hash(self) -> str:
        pass

    def get_name(self) -> tuple[str, str]:
        pass

    def _initialize_pconfig(self) -> ConfigDict:
        pass

    def _initialize_field_map(self) -> FieldMap:
        pass

    def _construct_field_map(self) -> None:
        pass

    def create_pydantic_model(self) -> type[PydanticModel]:
        pass

    def _process_field(self, field_name: str, field: Field | ComputedFieldDescription) -> None:
        pass

    def _process_orm_field(self, field_name: str, field: Field) -> None:
        pass

    def _process_computed_field_entry(self, field_name: str, field: ComputedFieldDescription) -> None:
        pass

    def _process_normal_field(self, field_name: str, field: Field, json_schema_extra: dict[str, Any], fconfig: dict[str, Any]) -> tuple[Any | None, bool]:
        pass

    def _process_single_field_relation(self, field_name: str, field: ForeignKeyFieldInstance | OneToOneFieldInstance | BackwardOneToOneRelation, json_schema_extra: dict[str, Any]) -> type[PydanticModel] | None:
        pass

    def _process_many_field_relation(self, field_name: str, field: BackwardFKRelation | ManyToManyFieldInstance) -> type[list[type[PydanticModel]]] | None:
        pass

    def _process_data_field(self, field_name: str, field: Field, json_schema_extra: dict[str, Any], fconfig: dict[str, Any]) -> Any | None:
        pass

    def _process_computed_field(self, field: ComputedFieldDescription) -> Any | None:
        pass

    @staticmethod
    def _create_submodel(cls: type[Model], *, stack: tuple[StackEntry, ...], exclude: tuple[str, ...]=(), include: tuple[str, ...]=(), computed: tuple[str, ...]=(), name: str | None=None, allow_cycles: bool=False, sort_alphabetically: bool | None=None) -> type[PydanticModel] | None:
        """Create a Pydantic submodel with recursion protection against cyclic references."""
        pass

    def _get_submodel(self, _model: type[Model] | None, field_name: str) -> type[PydanticModel] | None:
        """Get Pydantic model for the submodel"""
        pass

def pydantic_model_creator(cls: type[Model], *, name: str | None=None, exclude: tuple[str, ...] | None=None, include: tuple[str, ...] | None=None, computed: tuple[str, ...] | None=None, optional: tuple[str, ...] | None=None, allow_cycles: bool | None=None, sort_alphabetically: bool | None=None, exclude_readonly: bool=False, meta_override: type | None=None, model_config: ConfigDict | None=None, validators: dict[str, Any] | None=None, module: str=__name__) -> type[PydanticModel]:
    """
    Function to build `Pydantic Model <https://docs.pydantic.dev/latest/concepts/models/>`__ off Tortoise Model.

    :param cls: The Tortoise Model
    :param name: Specify a custom name explicitly, instead of a generated name.
    :param exclude: Extra fields to exclude from the provided model.
    :param include: Extra fields to include from the provided model.
    :param computed: Extra computed fields to include from the provided model.
    :param optional: Extra optional fields for the provided model.
    :param allow_cycles: Do we allow any cycles in the generated model?
        This is only useful for recursive/self-referential models.

        A value of ``False`` (the default) will prevent any and all backtracking.
    :param sort_alphabetically: Sort the parameters alphabetically instead of Field-definition order.

        The default order would be:

            * Field definition order +
            * order of reverse relations (as discovered) +
            * order of computed functions (as provided).
    :param exclude_readonly: Build a subset model that excludes any readonly fields
    :param meta_override: A PydanticMeta class to override model's values.
    :param model_config: A custom config to use as pydantic config.
    :param validators: A dictionary of methods that validate fields.
    :param module: The name of the module that the model belongs to.

        Note: Created pydantic model uses config_class parameter and PydanticMeta's
            config_class as its Config class's bases(Only if provided!), but it
            ignores ``fields`` config. pydantic_model_creator will generate fields by
            include/exclude/computed parameters automatically.
    """
    pass