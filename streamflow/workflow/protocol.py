from typing import Protocol, runtime_checkable

from streamflow.task import TaskProtocol
from streamflow.port import PortProtocol
from streamflow.node import NodeProtocol

@runtime_checkable
class WorkflowProtocol(Protocol):
    """
    The workflow objects contains metadata about nodes, ports and connections
    It is the static representation of a workflow.
    Contains managers for all aspects of the pipeline operation.

    However, it cannot run itself, instead, if relies on the ExecutionEngine. 
    """


    def add_task(
        self,
        task: TaskProtocol,
        execution_method: str = "async",
        input_ports: PortProtocol | list[PortProtocol] | None = None,
        output_ports: PortProtocol | list[PortProtocol] | None = None,
    ):
        """Adds a task to workflow, wraps it in a node"""
        ...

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
        ...
        
    def is_valid(self) -> bool:
        """
        Check if the workflow is valid.
        """
        ...
        
    def get_execution_order(self) -> list[NodeProtocol]:
        """
        Get the order in which nodes should be executed.
        Returns an empty list if the workflow has cycles.
        """
        ...