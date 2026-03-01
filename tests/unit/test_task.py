import pytest

from streamflow.node import TaskNode
from streamflow.task import make_task
from streamflow.task.config import TaskConfig
from tests.mocks import MockPort


def mock_task_func(data: str) -> str:
    return data


@pytest.fixture
def setup_task_node() -> TaskNode:
    task = make_task("task", mock_task_func, TaskConfig())
    node = TaskNode(
        task=task,
        execution_method="thread",
        input_ports=[MockPort("data", str)],
        output_ports=[MockPort("data", str)]
    )
    return node


# ========== TaskNode Tests ==========

def test_tasknode_initialization() -> None:
    """Test TaskNode initializes correctly with task"""
    task = make_task("my_task", mock_task_func, TaskConfig())
    
    node = TaskNode(
        task=task,
        execution_method="async"
    )
    
    assert node.name == "my_task"
    assert node.task == task
    assert node.execution_method == "async"


def test_tasknode_inherits_task_name() -> None:
    """Test TaskNode inherits name from task"""
    task = make_task("specific_task_name", mock_task_func, TaskConfig())
    
    node = TaskNode(task=task, execution_method="thread")
    
    assert node.name == "specific_task_name"
    assert node.task.name == "specific_task_name"


def test_tasknode_with_ports() -> None:
    """Test TaskNode can be initialized with ports"""
    task = make_task("task", mock_task_func, TaskConfig())
    input_ports = [MockPort("in", str)]
    output_ports = [MockPort("out", str)]
    
    node = TaskNode(
        task=task,
        execution_method="async",
        input_ports=input_ports,
        output_ports=output_ports
    )
    
    assert len(node.input_ports) == 1
    assert len(node.output_ports) == 1


def test_tasknode_attach_ports(setup_task_node) -> None:
    """Test TaskNode can attach additional ports"""
    node: TaskNode = setup_task_node

    new_input_port = MockPort("new_input", str)
    node.attach_input_ports(new_input_port)
    new_output_port = MockPort("new_output", str)
    node.attach_output_ports(new_output_port)

    assert len(node.input_ports) == 2
    assert len(node.output_ports) == 2


def test_tasknode_has_task_reference(setup_task_node) -> None:
    """Test TaskNode maintains reference to task"""
    node: TaskNode = setup_task_node
    
    assert hasattr(node, "task")
    assert node.task.name == "task"
    assert node.task.func == mock_task_func


def test_tasknode_different_execution_methods() -> None:
    """Test TaskNode can be created with different execution methods"""
    task = make_task("task", mock_task_func, TaskConfig())
    
    async_node = TaskNode(task=task, execution_method="async")
    thread_node = TaskNode(task=task, execution_method="thread")
    process_node = TaskNode(task=task, execution_method="process")
    
    assert async_node.execution_method == "async"
    assert thread_node.execution_method == "thread"
    assert process_node.execution_method == "process"


def test_tasknode_get_ports_by_name(setup_task_node) -> None:
    """Test TaskNode can retrieve ports by name"""
    node: TaskNode = setup_task_node
    
    input_port = node.get_input_port("data")
    output_port = node.get_output_port("data")
    
    assert input_port is not None
    assert output_port is not None
    assert input_port.name == "data"
    assert output_port.name == "data"

