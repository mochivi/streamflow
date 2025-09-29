from typing import Type, Any

from pydantic import BaseModel, ValidationError
from pydantic.type_adapter import TypeAdapter

from .protocol import PortProtocol    

class BasePort(PortProtocol):
    def __init__(
        self,
        name: str,
        schema: Type,
        optional: bool = False
    ) -> None:
        self._name: str = name
        self._schema: Type = schema
        self._optional: bool = optional
        self._enabled: bool = True # Always start as enabled
        self._validator = self._create_validator()

    def _create_validator(self):
        """Create a Pydantic validator from the schema type"""
        if isinstance(self._schema, type) and issubclass(self._schema, BaseModel):
            # Already a Pydantic model, create a TypeAdapter for it
            return TypeAdapter(self._schema)
        else:
            # For simple types or typing annotations, use TypeAdapter directly
            if self._optional:
                # Handle optional fields by using None | type annotation
                from typing import Union
                optional_type = Union[self._schema, None]
                return TypeAdapter(optional_type)
            else:
                return TypeAdapter(self._schema)

    def validate(self, data: Any) -> bool:
        """Validate data against the port schema"""
        try:
            if data is None and self._optional:
                return True
                
            # Use the validator to validate the data
            self._validator.validate_python(data)
            return True
        except ValidationError:
            return False
        except Exception as e:
            raise e

    @property
    def name(self) -> str:
        """Return the port name"""
        return self._name

    @property
    def schema(self) -> Type:
        """Return the port schema"""
        return self._schema

    @property
    def optional(self) -> bool:
        """Returns if this an optional port"""
        return self._optional

class Port(BasePort):
    pass