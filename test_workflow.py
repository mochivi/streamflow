#!/usr/bin/env python3
"""
Test script for running the workflow test code.
This script is at the root level so Python can properly resolve the streamflow package.
"""

# Import and run the workflow test code
from streamflow.workflow.workflow import Workflow, MockTask, MockPort

if __name__ == "__main__":
    # Create a simple workflow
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
    workflow.add_task(process_task, "thread", input_ports=[process_in], output_ports=[process_out])
    workflow.add_task(sink_task, "thread", input_ports=[sink_in])
    
    # Connect tasks (should be valid: source -> process -> sink)
    try:
        workflow.connect(source_task, source_out, process_task, process_in)
        workflow.connect(process_task, process_out, sink_task, sink_in)
        
        # Try to create an invalid cycle
        try:
            workflow.connect(sink_task, "output", source_task, "input")
            print("ERROR: Cycle detection failed!")
        except ValueError as e:
            print(f"SUCCESS: Cycle correctly detected: {e}")
        
        # Check if workflow is valid
        is_valid = workflow.is_valid()
        print(f"Workflow valid: {is_valid}")
        
        # Get execution order
        execution_order = workflow.get_execution_order()
        print(f"Execution order: {[node.name for node in execution_order]}")
        
    except Exception as e:
        print(f"Error building workflow: {e}")
        import traceback
        traceback.print_exc()
