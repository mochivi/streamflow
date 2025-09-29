from typing import Type

from .protocol import PortProtocol
from .port import Port

# Port factory
def make_port(name: str, schema: Type, kind: str = "default") -> PortProtocol:
    match kind:
        case "default":
            return Port(
                name=name,
                schema=schema,
            )
    raise ValueError(f"Unsupported port kind: {kind}")

__all__ = [
    "PortProtocol",
    "Port",
    "make_port"
]

