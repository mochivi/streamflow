from typing import Protocol, runtime_checkable, Type, Any

@runtime_checkable
class PortProtocol(Protocol):
    """Port defines data schemas in and out"""

    @property
    def name(self) -> str:
        """Return the port name"""
        ...

    @property
    def schema(self) -> Type:
        """Return the port schema"""
        ...

    @property
    def optional(self) -> bool:
        """Returns if this an optional port"""
        ...

    def validate(self, data: Any) -> bool:
        """Validate data against the port schema"""
        ...
