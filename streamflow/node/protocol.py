from typing import Protocol, runtime_checkable

from streamflow.port import PortProtocol

@runtime_checkable
class NodeProtocol(Protocol):
    """
    Node is a container abstraction
    Nodes have one or more attached input ports
    Nodes have zero or more attached output ports
    """

    @property
    def name(self) -> str:
        """Unique identifier for this node"""
        ...

    @property
    def input_ports(self) -> dict[str, PortProtocol]:
        """Available input connections"""
        ...

    @property
    def output_ports(self) -> dict[str, PortProtocol]:
        """Available output connections"""
        ...

    @property
    def execution_method(self) -> str:
        """"Return the node's execution method"""
        ...

    def attach_input_ports(self, ports: list[PortProtocol] | PortProtocol) -> None:
        """Attach one or more input ports"""      

    def get_input_port(self, name: str) -> PortProtocol | None:
        """Get some input port by name"""
        ...

    def attach_output_ports(self, ports: list[PortProtocol] | PortProtocol) -> None:
        """Attach one or more output ports"""
        ...

    def get_output_port(self, name: str) -> PortProtocol | None:
        """Get some output port by name"""
        ...
    
    def validate(self) -> bool:
        """Validate the node configuration"""
        ...