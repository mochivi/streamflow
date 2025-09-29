from streamflow.node import NodeRegistry
from streamflow.connection import ConnectionRegistry

class Registry:
    def __init__(self) -> None:
        self.nodes: NodeRegistry = NodeRegistry()
        self.connections: ConnectionRegistry = ConnectionRegistry()

    