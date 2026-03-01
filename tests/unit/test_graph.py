import pytest

from streamflow.graph import Graph
from streamflow.node import NodeProtocol
from streamflow.port import PortProtocol


class MockNode(NodeProtocol):
    """Mock node for graph testing"""
    def __init__(self, name: str, execution_method: str = "async"):
        self._name = name
        self._execution_method = execution_method
        self._input_ports: dict[str, PortProtocol] = {}
        self._output_ports: dict[str, PortProtocol] = {}
    
    @property
    def name(self) -> str:
        return self._name
    
    @property
    def input_ports(self) -> dict[str, PortProtocol]:
        return self._input_ports
    
    @property
    def output_ports(self) -> dict[str, PortProtocol]:
        return self._output_ports
    
    @property
    def execution_method(self) -> str:
        return self._execution_method
    
    def attach_input_ports(self, ports: list[PortProtocol] | PortProtocol) -> None:
        """Attach input port(s)"""
        if isinstance(ports, list):
            for port in ports:
                self._input_ports[port.name] = port
        else:
            self._input_ports[ports.name] = ports
    
    def get_input_port(self, name: str) -> PortProtocol | None:
        """Get input port by name"""
        return self._input_ports.get(name)
    
    def attach_output_ports(self, ports: list[PortProtocol] | PortProtocol) -> None:
        """Attach output port(s)"""
        if isinstance(ports, list):
            for port in ports:
                self._output_ports[port.name] = port
        else:
            self._output_ports[ports.name] = ports
    
    def get_output_port(self, name: str) -> PortProtocol | None:
        """Get output port by name"""
        return self._output_ports.get(name)
    
    def validate(self) -> bool:
        """Validate the node configuration"""
        return True


@pytest.fixture
def empty_graph() -> Graph:
    """Create an empty graph"""
    return Graph()


@pytest.fixture
def simple_graph() -> Graph:
    """Create a simple linear graph: A -> B -> C"""
    graph = Graph()
    node_a = MockNode("A")
    node_b = MockNode("B")
    node_c = MockNode("C")
    
    graph.add_connection(node_a, node_b)
    graph.add_connection(node_b, node_c)
    
    return graph


@pytest.fixture
def complex_graph() -> Graph:
    """
    Create a more complex DAG:
        A -> B -> D
        A -> C -> D
        D -> E
    """
    graph = Graph()
    node_a = MockNode("A")
    node_b = MockNode("B")
    node_c = MockNode("C")
    node_d = MockNode("D")
    node_e = MockNode("E")
    
    graph.add_connection(node_a, node_b)
    graph.add_connection(node_a, node_c)
    graph.add_connection(node_b, node_d)
    graph.add_connection(node_c, node_d)
    graph.add_connection(node_d, node_e)
    
    return graph


# ========== Basic Graph Operations ==========

def test_graph_initialization() -> None:
    """Test Graph initializes with empty structures"""
    graph = Graph()
    
    assert isinstance(graph.graph, dict)
    assert isinstance(graph.nodes, dict)
    assert len(graph.graph) == 0
    assert len(graph.nodes) == 0


def test_add_single_node() -> None:
    """Test adding a single node to the graph"""
    graph = Graph()
    node = MockNode("test_node")
    
    graph.add_node(node)
    
    assert "test_node" in graph.graph
    assert "test_node" in graph.nodes
    assert graph.nodes["test_node"] == node
    assert graph.graph["test_node"] == []


def test_add_multiple_nodes() -> None:
    """Test adding multiple nodes to the graph"""
    graph = Graph()
    node_a = MockNode("A")
    node_b = MockNode("B")
    node_c = MockNode("C")
    
    graph.add_node(node_a)
    graph.add_node(node_b)
    graph.add_node(node_c)
    
    assert len(graph.nodes) == 3
    assert "A" in graph.nodes
    assert "B" in graph.nodes
    assert "C" in graph.nodes


def test_add_duplicate_node() -> None:
    """Test that adding the same node twice doesn't duplicate it"""
    graph = Graph()
    node = MockNode("test")
    
    graph.add_node(node)
    graph.add_node(node)
    
    assert len(graph.nodes) == 1
    assert len(graph.graph) == 1


def test_add_connection_creates_edge() -> None:
    """Test adding a connection creates a directed edge"""
    graph = Graph()
    source = MockNode("source")
    target = MockNode("target")
    
    graph.add_connection(source, target)
    
    assert "source" in graph.graph
    assert "target" in graph.graph
    assert "target" in graph.graph["source"]
    assert "source" not in graph.graph["target"]  # Directed graph


def test_add_connection_adds_nodes() -> None:
    """Test that add_connection automatically adds nodes"""
    graph = Graph()
    source = MockNode("source")
    target = MockNode("target")
    
    graph.add_connection(source, target)
    
    assert "source" in graph.nodes
    assert "target" in graph.nodes
    assert graph.nodes["source"] == source
    assert graph.nodes["target"] == target


def test_add_multiple_connections() -> None:
    """Test adding multiple connections from one node"""
    graph = Graph()
    source = MockNode("source")
    target1 = MockNode("target1")
    target2 = MockNode("target2")
    
    graph.add_connection(source, target1)
    graph.add_connection(source, target2)
    
    assert len(graph.graph["source"]) == 2
    assert "target1" in graph.graph["source"]
    assert "target2" in graph.graph["source"]


def test_remove_connection() -> None:
    """Test removing a connection between nodes"""
    graph = Graph()
    source = MockNode("source")
    target = MockNode("target")
    
    graph.add_connection(source, target)
    assert "target" in graph.graph["source"]
    
    graph.remove_connection(source, target)
    assert "target" not in graph.graph["source"]


def test_remove_nonexistent_connection() -> None:
    """Test removing a connection that doesn't exist"""
    graph = Graph()
    source = MockNode("source")
    target = MockNode("target")
    
    graph.add_node(source)
    graph.add_node(target)
    
    # Should not raise an error
    graph.remove_connection(source, target)
    assert "target" not in graph.graph["source"]


def test_remove_connection_from_missing_source() -> None:
    """Test removing connection when source node doesn't exist"""
    graph = Graph()
    source = MockNode("source")
    target = MockNode("target")
    
    # Should not raise an error
    graph.remove_connection(source, target)


# ========== Cycle Detection Tests ==========

def test_empty_graph_has_no_cycle(empty_graph) -> None:
    """Test that an empty graph has no cycle"""
    assert empty_graph.has_cycle() is False


def test_single_node_has_no_cycle() -> None:
    """Test that a single node has no cycle"""
    graph = Graph()
    node = MockNode("A")
    graph.add_node(node)
    
    assert graph.has_cycle() is False


def test_linear_graph_has_no_cycle(simple_graph) -> None:
    """Test that a linear graph (A -> B -> C) has no cycle"""
    assert simple_graph.has_cycle() is False


def test_complex_dag_has_no_cycle(complex_graph) -> None:
    """Test that a complex DAG has no cycle"""
    assert complex_graph.has_cycle() is False


def test_simple_cycle_detected() -> None:
    """Test detection of a simple cycle (A -> B -> A)"""
    graph = Graph()
    node_a = MockNode("A")
    node_b = MockNode("B")
    
    graph.add_connection(node_a, node_b)
    graph.add_connection(node_b, node_a)
    
    assert graph.has_cycle() is True


def test_self_loop_cycle_detected() -> None:
    """Test detection of a self-loop (A -> A)"""
    graph = Graph()
    node_a = MockNode("A")
    
    graph.add_connection(node_a, node_a)
    
    assert graph.has_cycle() is True


def test_complex_cycle_detected() -> None:
    """Test detection of a cycle in a complex graph (A -> B -> C -> D -> B)"""
    graph = Graph()
    node_a = MockNode("A")
    node_b = MockNode("B")
    node_c = MockNode("C")
    node_d = MockNode("D")
    
    graph.add_connection(node_a, node_b)
    graph.add_connection(node_b, node_c)
    graph.add_connection(node_c, node_d)
    graph.add_connection(node_d, node_b)  # Creates cycle
    
    assert graph.has_cycle() is True


def test_disconnected_components_no_cycle() -> None:
    """Test graph with disconnected components but no cycles"""
    graph = Graph()
    # Component 1: A -> B
    node_a = MockNode("A")
    node_b = MockNode("B")
    # Component 2: C -> D
    node_c = MockNode("C")
    node_d = MockNode("D")
    
    graph.add_connection(node_a, node_b)
    graph.add_connection(node_c, node_d)
    
    assert graph.has_cycle() is False


def test_disconnected_components_with_cycle() -> None:
    """Test graph with disconnected components where one has a cycle"""
    graph = Graph()
    # Component 1: A -> B (no cycle)
    node_a = MockNode("A")
    node_b = MockNode("B")
    # Component 2: C -> D -> C (cycle)
    node_c = MockNode("C")
    node_d = MockNode("D")
    
    graph.add_connection(node_a, node_b)
    graph.add_connection(node_c, node_d)
    graph.add_connection(node_d, node_c)  # Creates cycle
    
    assert graph.has_cycle() is True


# ========== Topological Sort Tests ==========

def test_topological_sort_empty_graph(empty_graph) -> None:
    """Test topological sort on empty graph returns empty list"""
    result = empty_graph.topological_sort()
    
    assert result == []


def test_topological_sort_single_node() -> None:
    """Test topological sort with single node"""
    graph = Graph()
    node = MockNode("A")
    graph.add_node(node)
    
    result = graph.topological_sort()
    
    assert len(result) == 1
    assert result[0].name == "A"


def test_topological_sort_linear_graph(simple_graph) -> None:
    """Test topological sort on linear graph (A -> B -> C)"""
    result = simple_graph.topological_sort()
    
    assert len(result) == 3
    # A must come before B, B must come before C
    names = [node.name for node in result]
    assert names.index("A") < names.index("B")
    assert names.index("B") < names.index("C")


def test_topological_sort_complex_dag(complex_graph) -> None:
    """Test topological sort on complex DAG"""
    result = complex_graph.topological_sort()
    
    assert len(result) == 5
    names = [node.name for node in result]
    
    # A must come before B, C, D, E
    assert names.index("A") < names.index("B")
    assert names.index("A") < names.index("C")
    assert names.index("A") < names.index("D")
    assert names.index("A") < names.index("E")
    
    # B and C must come before D
    assert names.index("B") < names.index("D")
    assert names.index("C") < names.index("D")
    
    # D must come before E
    assert names.index("D") < names.index("E")


def test_topological_sort_with_cycle_returns_empty() -> None:
    """Test that topological sort returns empty list when graph has cycle"""
    graph = Graph()
    node_a = MockNode("A")
    node_b = MockNode("B")
    
    graph.add_connection(node_a, node_b)
    graph.add_connection(node_b, node_a)  # Creates cycle
    
    result = graph.topological_sort()
    
    assert result == []


def test_topological_sort_diamond_shape() -> None:
    r"""
    Test topological sort on diamond-shaped DAG:
        A
       / \
      B   C
       \ /
        D
    """
    graph = Graph()
    node_a = MockNode("A")
    node_b = MockNode("B")
    node_c = MockNode("C")
    node_d = MockNode("D")
    
    graph.add_connection(node_a, node_b)
    graph.add_connection(node_a, node_c)
    graph.add_connection(node_b, node_d)
    graph.add_connection(node_c, node_d)
    
    result = graph.topological_sort()
    
    assert len(result) == 4
    names = [node.name for node in result]
    
    # A must be first
    assert names[0] == "A"
    
    # D must be last
    assert names[3] == "D"
    
    # B and C must be in the middle (order doesn't matter)
    assert set(names[1:3]) == {"B", "C"}


def test_topological_sort_multiple_sources() -> None:
    """Test topological sort with multiple source nodes (no incoming edges)"""
    graph = Graph()
    node_a = MockNode("A")
    node_b = MockNode("B")
    node_c = MockNode("C")
    
    # Both A and B are sources, both point to C
    graph.add_connection(node_a, node_c)
    graph.add_connection(node_b, node_c)
    
    result = graph.topological_sort()
    
    assert len(result) == 3
    names = [node.name for node in result]
    
    # C must be last
    assert names[2] == "C"
    
    # A and B must come before C (order between them doesn't matter)
    assert set(names[:2]) == {"A", "B"}


def test_topological_sort_disconnected_components() -> None:
    """Test topological sort with disconnected components"""
    graph = Graph()
    # Component 1: A -> B
    node_a = MockNode("A")
    node_b = MockNode("B")
    # Component 2: C -> D
    node_c = MockNode("C")
    node_d = MockNode("D")
    
    graph.add_connection(node_a, node_b)
    graph.add_connection(node_c, node_d)
    
    result = graph.topological_sort()
    
    assert len(result) == 4
    names = [node.name for node in result]
    
    # Within each component, order must be maintained
    assert names.index("A") < names.index("B")
    assert names.index("C") < names.index("D")


def test_topological_sort_returns_node_objects(simple_graph) -> None:
    """Test that topological sort returns actual NodeProtocol objects"""
    result = simple_graph.topological_sort()
    
    assert all(isinstance(node, NodeProtocol) for node in result)
    assert all(isinstance(node, MockNode) for node in result)


# ========== Edge Cases ==========

def test_graph_with_isolated_nodes() -> None:
    """Test graph with nodes that have no connections"""
    graph = Graph()
    node_a = MockNode("A")
    node_b = MockNode("B")
    node_c = MockNode("C")
    
    graph.add_node(node_a)
    graph.add_node(node_b)
    graph.add_connection(node_b, node_c)
    
    assert graph.has_cycle() is False
    result = graph.topological_sort()
    assert len(result) == 3


def test_multiple_connections_between_same_nodes() -> None:
    """Test adding multiple connections between the same pair of nodes"""
    graph = Graph()
    source = MockNode("source")
    target = MockNode("target")
    
    graph.add_connection(source, target)
    graph.add_connection(source, target)
    
    # Should have duplicate entries in adjacency list
    assert graph.graph["source"].count("target") == 2

