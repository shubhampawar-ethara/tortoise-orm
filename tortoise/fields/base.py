from __future__ import annotations
import inspect
import operator
import sys
import warnings
from collections.abc import Callable
from enum import Enum
from functools import reduce
from typing import TYPE_CHECKING, Any, Generic, TypeVar, overload
from pypika_tortoise.terms import Term
from tortoise.exceptions import ConfigurationError, ValidationError
from tortoise.validators import Validator
if TYPE_CHECKING:
    from tortoise.models import Model
if sys.version_info >= (3, 11):
    from enum import StrEnum
else:

    class StrEnum(str, Enum):
        __str__ = str.__str__
VALUE = TypeVar('VALUE')

class _DB_DEFAULT_NOT_SET:
    """Sentinel indicating db_default was not provided."""

    def __repr__(self) -> str:
        return 'NOT_PROVIDED'

    def __bool__(self) -> bool:
        return False
DB_DEFAULT_NOT_SET = _DB_DEFAULT_NOT_SET()

class DatabaseDefault:
    """Sentinel indicating that the database should apply its default value.

    When a field has ``db_default`` and the user does not provide a value,
    this object is set as the attribute value on the model instance.

    During INSERT compilation it is detected via ``isinstance()`` checks:
    - Single-insert path: columns with DatabaseDefault are omitted from the
      INSERT statement, so the DB applies its DEFAULT.
    - Bulk-insert path: columns where *all* instances hold DatabaseDefault
      are omitted; mixed usage raises ``OperationalError``.
    """

    def __init__(self, field: Field) -> None:
        self.field = field

    def __repr__(self) -> str:
        return f'DatabaseDefault({self.field.model_field_name!r})'

    def __str__(self) -> str:
        return '<DB_DEFAULT>'

    def __bool__(self) -> bool:
        """Returns False so that ``if instance.field:`` is falsy for unset db_default fields.

        This is consistent with "no value has been set yet". Users who need to
        distinguish between DatabaseDefault and other falsy values should use
        ``isinstance(value, DatabaseDefault)``.
        """
        return False

class OnDelete(StrEnum):
    CASCADE = 'CASCADE'
    RESTRICT = 'RESTRICT'
    SET_NULL = 'SET NULL'
    SET_DEFAULT = 'SET DEFAULT'
    NO_ACTION = 'NO ACTION'
CASCADE = OnDelete.CASCADE
RESTRICT = OnDelete.RESTRICT
SET_NULL = OnDelete.SET_NULL
SET_DEFAULT = OnDelete.SET_DEFAULT
NO_ACTION = OnDelete.NO_ACTION

class _FieldMeta(type):

    def __new__(mcs, name: str, bases: tuple[type, ...], attrs: dict) -> type:
        if len(bases) > 1 and bases[0] is Field:
            cls = type.__new__(mcs, name, (bases[0],), attrs)
            field_type = bases[1] if len(bases) == 2 else reduce(operator.or_, bases[1:])
            setattr(cls, 'field_type', field_type)
            return cls
        return type.__new__(mcs, name, bases, attrs)

class Field(Generic[VALUE], metaclass=_FieldMeta):
    """
    Base Field type.

    :param source_field: Provide a source_field name if the DB column name needs to be
        something specific instead of generated off the field name.
    :param generated: Is this field DB-generated?
    :param primary_key: Is this field a Primary Key? Can only have a single such field on the Model,
        and if none is specified it will autogenerate a default primary key called ``id``.
    :param null: Is this field nullable?
    :param default: A default value for the field if not specified on Model creation.
        This can also be a callable for dynamic defaults in which case we will call it.
        The default value will not be part of the schema.
    :param db_default: A database-level default value. This can be a static value or an
        instance of :class:`~tortoise.fields.db_defaults.SqlDefault`
    :param unique: Is this field unique?
    :param db_index: Should this field be indexed by itself?
    :param description: Field description. Will also appear in ``Tortoise.describe_model()``
        and as DB comments in the generated DDL.
    :param validators: Validators for this field.

    **Class Attributes:**
    These attributes needs to be defined when defining an actual field type.

    .. attribute:: field_type
        :annotation: type[Any]

        The Python type the field is.
        If adding a type as a mixin, _FieldMeta will automatically set this to that.

    .. attribute:: indexable
        :annotation: bool = True

        Is the field indexable? Set to False if this field can't be indexed reliably.

    .. attribute:: has_db_field
        :annotation: bool = True

        Does this field have a direct corresponding DB column? Or is the field virtualized?

    .. attribute:: skip_to_python_if_native
        :annotation: bool = False

        If the DB driver natively supports this Python type, should we skip it?
        This is for optimization purposes only, where we don't need to force type conversion
        between Python and the DB.

    .. attribute:: allows_generated
        :annotation: bool = False

        Is this field able to be DB-generated?

    .. attribute:: function_cast
        :annotation: Optional[pypika_tortoise.Term] = None

        A casting term that we need to apply in case the DB needs emulation help.

    .. attribute:: SQL_TYPE
        :annotation: str

        The SQL type as a string that the DB will use.

    .. attribute:: GENERATED_SQL
        :annotation: str

        The SQL that instructs the DB to auto-generate this field.
        Required if ``allows_generated`` is ``True``.

    **Per-DB overrides:**

    One can specify per-DB overrides of any of the class attributes,
    or the ``to_db_value`` or ``to_python_value`` methods.

    To do so, specify a inner class in the form of :samp:`class _db__{SQL_DIALECT}:` like so:

    .. code-block:: py3

        class _db_sqlite:
            SQL_TYPE = "VARCHAR(40)"
            skip_to_python_if_native = False

            def function_cast(self, term: Term) -> Term:
                return functions.Cast(term, SqlTypes.NUMERIC)

    Tortoise will then use the overridden attributes/functions for that dialect.
    If you need a dynamic attribute, you can use a property.
    """
    field_type: type[Any] = None
    indexable: bool = True
    has_db_field: bool = True
    skip_to_python_if_native: bool = False
    allows_generated: bool = False
    function_cast: Callable[[Term], Term] | None = None
    SQL_TYPE: str = None
    GENERATED_SQL: str = None
    if TYPE_CHECKING:

        def __new__(cls, *args: Any, **kwargs: Any) -> Field[VALUE]:
            return super().__new__(cls)

        @overload
        def __get__(self, instance: None, owner: type[Model]) -> Field[VALUE]:
            ...

        @overload
        def __get__(self, instance: Model, owner: type[Model]) -> VALUE:
            ...

        def __get__(self, instance: Model | None, owner: type[Model]) -> Field[VALUE] | VALUE:
            ...

        def __set__(self, instance: Model, value: VALUE) -> None:
            ...

    def __init__(self, source_field: str | None=None, generated: bool=False, primary_key: bool | None=None, null: bool=False, default: Any=None, db_default: Any=DB_DEFAULT_NOT_SET, unique: bool=False, db_index: bool | None=None, description: str | None=None, model: Model | None=None, validators: list[Validator | Callable] | None=None, **kwargs: Any) -> None:
        if (index := kwargs.pop('index', None)) is not None:
            if db_index is None:
                warnings.warn('`index` is deprecated, please use `db_index` instead', DeprecationWarning, stacklevel=2)
                db_index = index
            elif db_index != index:
                raise ConfigurationError(f"{self.__class__.__name__} can't set both db_index and index")
        if not self.indexable and (unique or db_index):
            raise ConfigurationError(f"{self.__class__.__name__} can't be indexed")
        if (pk := kwargs.pop('pk', None)) is not None:
            if primary_key is None:
                warnings.warn('`pk` is deprecated, please use `primary_key` instead', DeprecationWarning, stacklevel=2)
                primary_key = pk
            elif primary_key != pk:
                raise ConfigurationError(f"{self.__class__.__name__} can't set both primary_key and pk")
        if null:
            if pk:
                raise ConfigurationError(f"{self.__class__.__name__} can't be both null=True and pk=True")
            if primary_key:
                raise ConfigurationError(f"{self.__class__.__name__} can't be both null=True and primary_key=True")
        if primary_key:
            db_index = True
            unique = True
        self.source_field = source_field
        self.generated = generated
        self.pk = bool(primary_key)
        self.default = default
        self.db_default = db_default
        if self.has_db_default() and callable(self.db_default):
            raise ConfigurationError(f'{self.__class__.__name__}: db_default must be a static value or SqlDefault(...), not a callable')
        self.null = null
        self.unique = unique
        self.index = bool(db_index)
        self.model_field_name = ''
        self.description = description
        self.docstring: str | None = None
        self.validators: list[Validator | Callable] = validators or []
        self.model: type[Model] = model
        self.reference: Field | None = None

    def __copy__(self) -> Field:
        cls = self.__class__
        result = cls.__new__(cls)
        result.__dict__.update(self.__dict__)
        result.validators = list(self.validators)
        return result

    def to_db_value(self, value: Any, instance: type[Model] | Model) -> Any:
        """
        Converts from the Python type to the DB type.

        :param value: Current python value in model.
        :param instance: Model class or Model instance provided to look up.

            Due to metacoding, to determine if this is an instance reliably, please do a:

            .. code-block:: py3

                if hasattr(instance, "_saved_in_db"):
        """
        pass

    def to_python_value(self, value: Any) -> Any:
        """
        Converts from the DB type to the Python type.

        :param value: Value from DB
        """
        pass

    def validate(self, value: Any) -> None:
        """
        Validate whether given value is valid

        :param value: Value to be validation
        :raises ValidationError: If validator check is not passed
        """
        pass

    def has_db_default(self) -> bool:
        pass

    @property
    def required(self) -> bool:
        """
        Returns ``True`` if the field is required to be provided.

        It needs to be non-nullable and not have a default or be DB-generated to be required.
        """
        pass

    def get_db_default_value(self) -> DatabaseDefault | None:
        """Return a DatabaseDefault instance if this field has a db_default, else None."""
        pass

    @property
    def constraints(self) -> dict:
        """
        Returns a dict with constraints defined in the Pydantic/JSONSchema format.
        """
        pass

    def _get_dialects(self) -> dict[str, dict]:
        pass

    def get_db_field_type(self) -> str:
        """
        Returns the DB field type for this field for the current dialect.
        """
        pass

    def get_db_field_types(self) -> dict[str, str] | None:
        """
        Returns the DB types for this field.

        :return: A dictionary that is keyed by dialect.
            A blank dialect `""` means it is the default DB field type.
        """
        pass

    def get_for_dialect(self, dialect: str, key: str) -> Any:
        """
        Returns a field by dialect override.

        :param dialect: The requested SQL Dialect.
        :param key: The attribute/method name.
        """
        pass

    def describe(self, serializable: bool) -> dict:
        """
        Describes the field.

        :param serializable:
            ``False`` if you want raw python objects,
            ``True`` for JSON-serializable data. (Defaults to ``True``)

        :return:
            A dictionary containing the field description.

            (This assumes ``serializable=True``, which is the default):

            .. code-block:: python3

                {
                    "name":         str     # Field name
                    "field_type":   str     # Field type
                    "db_column":    str     # Name of DB column
                                            #  Optional: Only for pk/data fields
                    "raw_field":    str     # Name of raw field of the Foreign Key
                                            #  Optional: Only for Foreign Keys
                    "db_field_types": dict  # DB Field types for default and DB overrides
                    "python_type":  str     # Python type
                    "generated":    bool    # Is the field generated by the DB?
                    "nullable":     bool    # Is the column nullable?
                    "unique":       bool    # Is the field unique?
                    "indexed":      bool    # Is the field indexed?
                    "default":      ...     # The default value (coerced to int/float/str/bool/null)
                    "description":  str     # Description of the field (nullable)
                    "docstring":    str     # Field docstring (nullable)
                }

            When ``serializable=False`` is specified some fields are not coerced to valid
            JSON types. The changes are:

            .. code-block:: python3

                {
                    "field_type":   Field   # The Field class used
                    "python_type":  Type    # The actual Python type
                    "default":      ...     # The default value as native type OR a callable
                }
        """
        pass

    def deconstruct(self) -> tuple[str, list[Any], dict[str, Any]]:
        pass