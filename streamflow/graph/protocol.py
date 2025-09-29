from typing import Protocol, runtime_checkable

from streamflow.node import NodeProtocol

@runtime_checkable
class GraphProtocol(Protocol):
    def add_node(self, node: NodeProtocol):
        """Add a new node to the graph"""
        ...

    def add_connection(self, source: NodeProtocol, target: NodeProtocol):
        """Add a connection between two nodes"""
        ...
        
    def remove_connection(self, source: NodeProtocol, target: NodeProtocol):
        """Remove a connection between two nodes"""
        ...

    def has_cycle(self) -> bool:
        """Returns whether there is a cycle in the Graph using the DFS algorightm"""
        ...

    def topological_sort(self) -> list[NodeProtocol]:
        """
        Returns nodes sorted topologically.
        Returns an empty list if the graph has cycles.
        """
        ...