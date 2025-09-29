import uuid
from typing import TYPE_CHECKING
from collections import namedtuple

if TYPE_CHECKING:
    from streamflow.node import NodeProtocol
    from streamflow.port import PortProtocol

from streamflow.connection.protocol import BufferProtocol, ConnectionProtocol

class Connection(ConnectionProtocol):
    def __init__(
        self,
        source_node: "NodeProtocol",
        source_port: "PortProtocol",
        target_node: "NodeProtocol",
        target_port: "PortProtocol",
        buffer: BufferProtocol
    ) -> None:
        self._id: uuid.UUID = uuid.uuid4()
        self.buffer = buffer

        Source = namedtuple("source", "node port")
        self.source = Source

    @property
    def id(self) -> str:
        return str(self._id)