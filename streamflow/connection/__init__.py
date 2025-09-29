from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from streamflow.node import NodeProtocol
    from streamflow.port import PortProtocol
from .registry import ConnectionRegistry
from .connection import Connection
from .buffer import create_buffer

def make_connection(
    source_node: "NodeProtocol",
    source_port: "PortProtocol",
    source_execution_method: str,
    target_node: "NodeProtocol",
    target_port: "PortProtocol",
    target_execution_method: str,
    buffer_size: int | None,
) -> Connection:
    # Find out buffer's queue implementation
    if "process" in [source_execution_method, target_execution_method]:
        queue_kind = "process"
    elif "thread" in [source_execution_method, target_execution_method]:
        queue_kind = "thread"
    else:
        queue_kind = "async"

    if buffer_size is None:
        buffer_size = 100
        
    buffer = create_buffer(buffer_size, queue_kind)

    return Connection(source_node, source_port, target_node, target_port, buffer)


__all__ = [
    "ConnectionRegistry",
    "make_connection"
]