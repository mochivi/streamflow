from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from streamflow.node import NodeProtocol

from streamflow.graph.protocol import GraphProtocol

class Graph(GraphProtocol):
    def __init__(self) -> None:
        self.graph: dict[str, list[str]] = {}  # Maps node name -> list of neighbor node names
        self.nodes: dict[str, "NodeProtocol"] = {}  # Maps node name -> "NodeProtocol" object

    def add_node(self, node: "NodeProtocol"):
        """Add a new node to the graph"""
        if node.name not in self.graph:
            self.graph[node.name] = []
            self.nodes[node.name] = node
        
    def add_connection(self, source: "NodeProtocol", target: "NodeProtocol"):       
        """Add a connection between two nodes"""
        self.add_node(source)
        self.add_node(target)
        self.graph[source.name].append(target.name) # Directed only graph
        
    def remove_connection(self, source: "NodeProtocol", target: "NodeProtocol"):
        """Remove a connection between two nodes"""
        if source.name in self.graph and target.name in self.nodes:
            if target.name in self.graph[source.name]:
                self.graph[source.name].remove(target.name)

    def has_cycle(self) -> bool:
        """Returns whether there is a cycle in the Graph using the DFS algorithm"""
        visited = {}  # Keeps track of visited nodes
        rec_stack = {}  # Keeps track of nodes in current recursion stack
        
        # Initialize all nodes as not visited
        for node in self.graph:
            visited[node] = False
            rec_stack[node] = False
            
        # Call the recursive helper function for all nodes
        for node in self.graph:
            if not visited[node]:
                if self._is_cyclic_util(node, visited, rec_stack):
                    return True
        return False
        
    def _is_cyclic_util(self, node: str, visited: dict, rec_stack: dict) -> bool:
        """Helper function for cycle detection using DFS"""
        # Mark the current node as visited and add to recursion stack
        visited[node] = True
        rec_stack[node] = True
        
        # Recur for all neighbors
        for neighbor in self.graph[node]:
            # If the neighbor is not visited, check if it forms a cycle
            if not visited[neighbor]:
                if self._is_cyclic_util(neighbor, visited, rec_stack):
                    return True
            # If the neighbor is already in the recursion stack, we have a cycle
            elif rec_stack[neighbor]:
                return True
                
        # Remove the node from recursion stack
        rec_stack[node] = False
        return False

    def topological_sort(self) -> list["NodeProtocol"]:
        """
        Returns nodes sorted topologically (Kahn's algorithm)
        
        This is useful for determining the execution order of tasks.
        Returns an empty list if the graph has cycles.
        Returns a list of "NodeProtocol" objects.
        """
        # Check for cycles first - topological sort only works on DAGs
        if self.has_cycle():
            return []
            
        # Create a copy of the graph
        in_degree = {node: 0 for node in self.graph}
        
        # Count in-degrees
        for node in self.graph:
            for neighbor in self.graph[node]:
                in_degree[neighbor] += 1
                
        # Collect nodes with no incoming edges (in-degree = 0)
        queue = [node for node in self.graph if in_degree[node] == 0]
        
        # Initialize result
        topo_order = []
        
        # Process until queue is empty
        while queue:
            # Pop a node from queue
            current = queue.pop(0)
            topo_order.append(current)
            
            # Reduce in-degree of adjacent nodes by 1
            # If in-degree becomes 0, add to queue
            for neighbor in self.graph[current]:
                in_degree[neighbor] -= 1
                if in_degree[neighbor] == 0:
                    queue.append(neighbor)
                    
        # Convert node names back to "NodeProtocol" objects
        return [self.nodes[node_name] for node_name in topo_order]