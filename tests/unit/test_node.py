import pytest

from streamflow.node.node import BaseNode
from tests.mocks import MockPort


@pytest.fixture
def setup_base_node() -> BaseNode:
    node = BaseNode(
        name="base_node",
        execution_method="async",
        input_ports=[MockPort("input1", str)],
        output_ports=[MockPort("output1", str)]
    )
    return node


# ========== BaseNode Tests ==========

def test_basenode_initialization() -> None:
    """Test BaseNode initializes with correct attributes"""
    node = BaseNode(
        name="test_node",
        execution_method="async"
    )
    
    assert node.name == "test_node"
    assert node.execution_method == "async"
    assert len(node.input_ports) == 0
    assert len(node.output_ports) == 0


def test_basenode_with_ports_initialization() -> None:
    """Test BaseNode initializes with ports"""
    input_port = MockPort("in", str)
    output_port = MockPort("out", int)
    
    node = BaseNode(
        name="test_node",
        execution_method="thread",
        input_ports=[input_port],
        output_ports=[output_port]
    )
    
    assert len(node.input_ports) == 1
    assert len(node.output_ports) == 1
    assert "in" in node.input_ports
    assert "out" in node.output_ports


def test_basenode_name_property(setup_base_node) -> None:
    """Test node name property is accessible"""
    node: BaseNode = setup_base_node
    assert node.name == "base_node"


def test_basenode_execution_method_property(setup_base_node) -> None:
    """Test execution_method property is accessible"""
    node: BaseNode = setup_base_node
    assert node.execution_method == "async"


def test_basenode_attach_single_input_port(setup_base_node) -> None:
    """Test attaching a single input port"""
    node: BaseNode = setup_base_node
    new_port = MockPort("input2", int)
    
    node.attach_input_ports(new_port)
    
    assert len(node.input_ports) == 2
    assert "input2" in node.input_ports


def test_basenode_attach_multiple_input_ports(setup_base_node) -> None:
    """Test attaching multiple input ports at once"""
    node: BaseNode = setup_base_node
    new_ports = [MockPort("input2", int), MockPort("input3", float)]
    
    node.attach_input_ports(new_ports)
    
    assert len(node.input_ports) == 3
    assert "input2" in node.input_ports
    assert "input3" in node.input_ports


def test_basenode_attach_single_output_port(setup_base_node) -> None:
    """Test attaching a single output port"""
    node: BaseNode = setup_base_node
    new_port = MockPort("output2", int)
    
    node.attach_output_ports(new_port)
    
    assert len(node.output_ports) == 2
    assert "output2" in node.output_ports


def test_basenode_attach_multiple_output_ports(setup_base_node) -> None:
    """Test attaching multiple output ports at once"""
    node: BaseNode = setup_base_node
    new_ports = [MockPort("output2", int), MockPort("output3", float)]
    
    node.attach_output_ports(new_ports)
    
    assert len(node.output_ports) == 3
    assert "output2" in node.output_ports
    assert "output3" in node.output_ports


def test_basenode_attach_invalid_input_port_type() -> None:
    """Test that attaching invalid port type raises ValueError"""
    node = BaseNode("test", "async")
    
    with pytest.raises(ValueError, match="ports must be a 'Port' or list of 'Port'"):
        node.attach_input_ports("invalid_port")


def test_basenode_attach_invalid_output_port_type() -> None:
    """Test that attaching invalid port type raises ValueError"""
    node = BaseNode("test", "async")
    
    with pytest.raises(ValueError, match="ports must be a 'Port' or list of 'Port'"):
        node.attach_output_ports("invalid_port")


def test_basenode_get_existing_input_port(setup_base_node) -> None:
    """Test retrieving an existing input port by name"""
    node: BaseNode = setup_base_node
    
    port = node.get_input_port("input1")
    
    assert port is not None
    assert port.name == "input1"


def test_basenode_get_nonexistent_input_port(setup_base_node) -> None:
    """Test retrieving a non-existent input port returns None"""
    node: BaseNode = setup_base_node
    
    port = node.get_input_port("nonexistent")
    
    assert port is None


def test_basenode_get_existing_output_port(setup_base_node) -> None:
    """Test retrieving an existing output port by name"""
    node: BaseNode = setup_base_node
    
    port = node.get_output_port("output1")
    
    assert port is not None
    assert port.name == "output1"


def test_basenode_get_nonexistent_output_port(setup_base_node) -> None:
    """Test retrieving a non-existent output port returns None"""
    node: BaseNode = setup_base_node
    
    port = node.get_output_port("nonexistent")
    
    assert port is None


def test_basenode_input_ports_dict_access(setup_base_node) -> None:
    """Test that input_ports can be accessed as dict"""
    node: BaseNode = setup_base_node
    
    assert isinstance(node.input_ports, dict)
    assert "input1" in node.input_ports
    assert node.input_ports["input1"].name == "input1"


def test_basenode_output_ports_dict_access(setup_base_node) -> None:
    """Test that output_ports can be accessed as dict"""
    node: BaseNode = setup_base_node
    
    assert isinstance(node.output_ports, dict)
    assert "output1" in node.output_ports
    assert node.output_ports["output1"].name == "output1"