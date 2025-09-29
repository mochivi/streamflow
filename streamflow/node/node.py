from streamflow.port import PortProtocol
from streamflow.task import TaskProtocol
from .protocol import NodeProtocol

class BaseNode(NodeProtocol):
    """
    Node is a container abstraction
    Nodes have one or more attached input ports
    Nodes have zero or more attached output ports
    """

    def __init__(
        self,
        name: str,
        execution_method: str,
        input_ports: list[PortProtocol] | None = None,
        output_ports: list[PortProtocol] | None = None,
    ) -> None:
        self._name: str = name
        self._execution_method: str = execution_method
        self._input_ports: dict[str, PortProtocol] = {}
        self._output_ports: dict[str, PortProtocol] = {}

        if input_ports is not None:
            self.attach_input_ports(input_ports)
        if output_ports is not None:
            self.attach_output_ports(output_ports)

    @property
    def name(self) -> str:
        """Unique identifier for this node"""
        return self._name

    @property
    def input_ports(self) -> dict:
        """Available input connections"""
        return self._input_ports
    
    @property
    def output_ports(self) -> dict[str, PortProtocol]:
        """Available output connections"""
        return self._output_ports

    @property
    def execution_method(self) -> str:
        """"Return the node's execution method"""
        return self._execution_method

    def attach_input_ports(self, ports: list[PortProtocol] | PortProtocol) -> None:
        """Attach input port"""
        if isinstance(ports, list):
            for port in ports:
                self._input_ports[port.name] = port
        elif isinstance(ports, PortProtocol):
            self._input_ports[ports.name] = ports
        else:
            raise ValueError("ports must be a 'Port' or list of 'Port'")    

    def get_input_port(self, name: str) -> PortProtocol | None:
        """Get some input port by name"""
        for port_name, port in self._input_ports.items():
            if port_name == name:
                return port
        return None

    def attach_output_ports(self, ports: list[PortProtocol] | PortProtocol) -> None:
        """Attach output port"""
        if isinstance(ports, list):
            for port in ports:
                self._output_ports[port.name] = port
        elif isinstance(ports, PortProtocol):
            self._output_ports[ports.name] = ports
        else:
            raise ValueError("ports must be a 'Port' or list of 'Port'")
    
    def get_output_port(self, name: str) -> PortProtocol | None:
        """Get some output port by name"""
        for port_name, port in self._output_ports.items():
            if port_name == name:
                return port
        return None

    # TODO!
    def validate(self) -> bool:
        """Validate the node configuration"""
        ...

class TaskNode(BaseNode):
    def __init__(
        self,
        task: TaskProtocol,
        execution_method: str,
        input_ports: list[PortProtocol] | None = None,
        output_ports: list[PortProtocol] | None = None
    ) -> None:
        super().__init__(task.name, execution_method, input_ports, output_ports)
        self.task = task