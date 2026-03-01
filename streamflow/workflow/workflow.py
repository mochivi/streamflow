from streamflow.workflow.protocol import WorkflowProtocol
from streamflow.workflow.registry import Registry

from streamflow.task import TaskProtocol
from streamflow.port import PortProtocol
from streamflow.node import NodeProtocol, TaskNode
from streamflow.graph import GraphProtocol, Graph
from streamflow.connection import make_connection

class Workflow(WorkflowProtocol):
    def __init__(self) -> None:
        self.graph: "GraphProtocol" = Graph()
        self.registry: Registry = Registry()
        
    def is_valid(self) -> bool:
        """
        Check if the workflow is valid:
        - No cycles
        - All connections are valid
        """
        # Check for cycles
        if self.graph.has_cycle():
            return False
            
        # TODO: Add more validations here
        return True
        ×¥¥
    def get_execution_order(self) -> list[NodeProtocol]:
        """
        Get the order in which nodes should be executed.
        Returns an empty list if the workflow has cycles.
        """
        return self.graph.topological_sort()

    def add_task(
        self,
        task: "TaskProtocol",
        execution_method: str = "async",
        input_ports: PortProtocol | list[PortProtocol] | None = None,
        output_ports: PortProtocol | list[PortProtocol] | None = None,
    ):
        """Adds a task to workflow, wraps it in a node"""
        # Identify input/output ports for task, if not provided
        _input_ports = []
        if input_ports is None:
            _input_ports = None # TODO! - auto detect ports
        else:
            if isinstance(input_ports, PortProtocol):
                _input_ports = [input_ports]
        
        _output_ports = []
        if output_ports is None:
            _output_ports = None # TODO! - auto detect ports
        else:
            if isinstance(output_ports, PortProtocol):
                _output_ports = [output_ports]

        # Wrap the task in a node
        task_node = TaskNode(
            task=task,
            execution_method=execution_method,
            input_ports=_input_ports,
            output_ports=_output_ports
        )
        self.registry.nodes.register(task_node)

        # Add node to the graph
        self.graph.add_node(task_node)

    def connect(
        self,
        source_task:  str | TaskProtocol,
        source_port: str | PortProtocol,
        target_task: str | TaskProtocol,
        target_port: str | PortProtocol,
        buffer_size: int | None = None
    ) -> None:
        """
        Connects two nodes.
        """
        # Get the nodes from the registry by the task name
        source_task_name: str = source_task.name if isinstance(source_task, TaskProtocol) else source_task
        target_task_name: str = target_task.name if isinstance(target_task, TaskProtocol) else target_task
        source_node: NodeProtocol | None = self.registry.nodes.get(source_task_name)
        target_node: NodeProtocol | None = self.registry.nodes.get(target_task_name)
        if source_node is None or target_node is None:
            raise ValueError(f"Node not found")

        # Get the ports from the nodes if the user provided string identifiers
        if isinstance(source_port, str):
            port = source_node.get_output_port(source_port)
            if port is None:
                raise Exception(f"Cannot connect source node: output port '{source_port}' not found")
            source_port = port
        else:
            # Has no effect if port is already attached
            source_node.attach_output_ports(ports=source_port)

        if isinstance(target_port, str):
            port = target_node.get_input_port(target_port)
            if port is None:
                raise Exception(f"Cannot connect target node: input port '{target_port}' not found")
            target_port = port
        else:
            # Has no effect if port is already attached
            target_node.attach_input_ports(ports=target_port)

        # Temporarily add the connection to the graph to check for cycles
        self.graph.add_connection(source_node, target_node)
        
        # Check if this creates a cycle
        if self.graph.has_cycle():
            # If we have a cycle, remove the connection and raise an error
            self.graph.remove_connection(source_node, target_node)
            raise ValueError(f"Connection from {source_node.name} to {target_node.name} would create a cycle")
            
        # Check if connection is valid: output -> input (must match types)
        connection = make_connection(
            source_node, source_port, source_node.execution_method,
            target_node, target_port, target_node.execution_method,
            buffer_size
        )
        self.registry.connections.register(connection)