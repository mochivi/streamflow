"""
Integration tests for the Workflow class.
Tests the entire workflow functionality including:
- Task creation and registration
- Port connection
- Graph management and cycle detection
- Execution order determination
"""
import pytest

from streamflow.workflow.workflow import Workflow
from tests.mocks import MockTask, MockPort


@pytest.fixture
def setup_workflow():
    workflow = Workflow()
    
    # Create tasks
    source_task = MockTask("source")
    process_task = MockTask("process")
    sink_task = MockTask("sink")
    
    # Create ports
    source_out = MockPort("output", str)
    process_in = MockPort("input", str)
    process_out = MockPort("output", str)
    sink_in = MockPort("input", str)

    # Add tasks to workflow
    workflow.add_task(source_task, "thread", output_ports=[source_out])
    workflow.add_task(process_task, "thread", 
                          input_ports=[process_in], 
                          output_ports=[process_out])
    workflow.add_task(sink_task, "thread", input_ports=[sink_in])
    
    return workflow, source_task, process_task, sink_task, source_out, process_in, process_out, sink_in


def test_valid_connections(setup_workflow):
    """Test that valid connections can be established."""
    workflow, source_task, process_task, sink_task, source_out, process_in, process_out, sink_in = setup_workflow
    
    # Connect source -> process -> sink (linear pipeline)
    workflow.connect(source_task, source_out, 
                         process_task, process_in)
    workflow.connect(process_task, process_out, 
                         sink_task, sink_in)
    
    # Verify workflow is valid
    assert workflow.is_valid()


def test_cycle_detection(setup_workflow):
    """Test that cycles are properly detected and prevented."""
    workflow, source_task, process_task, sink_task, source_out, process_in, process_out, sink_in = setup_workflow
    
    # Create a valid workflow first
    workflow.connect(source_task, source_out, 
                         process_task, process_in)
    workflow.connect(process_task, process_out, 
                         sink_task, sink_in)
    
    # Now attempt to create a cycle on the process_task (process_out -> process_in)
    # This should raise a ValueError as it creates a cycle
    with pytest.raises(ValueError):
        workflow.connect(process_task, process_out, 
                             process_task, process_in)


def test_execution_order(setup_workflow):
    """Test that the execution order is determined correctly."""
    workflow, source_task, process_task, sink_task, source_out, process_in, process_out, sink_in = setup_workflow
    
    # Create a valid workflow
    workflow.connect(source_task, source_out, 
                         process_task, process_in)
    workflow.connect(process_task, process_out, 
                         sink_task, sink_in)
    
    # Get execution order
    execution_order = workflow.get_execution_order()
    
    # Verify correct order: source -> process -> sink
    assert len(execution_order) == 3
    
    # Extract just the names for easier assertion
    order_names = [node.name for node in execution_order]
    
    # The order should be source -> process -> sink
    # Note: topological sort isn't unique if there are independent paths,
    # but in this linear workflow the order is deterministic
    assert order_names[0] == "source"
    assert order_names[1] == "process"
    assert order_names[2] == "sink"
