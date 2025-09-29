"""
Mock objects for testing.
"""
from streamflow.task import TaskProtocol
from streamflow.port import PortProtocol


class MockPort(PortProtocol):
    def __init__(self, name: str, schema_type: type = str, optional: bool = False):
        self._name = name
        self._schema = schema_type
        self._optional = optional
        
    @property
    def name(self) -> str:
        return self._name
        
    @property
    def schema(self) -> type:
        return self._schema
        
    @property
    def optional(self) -> bool:
        return self._optional
        
    def validate(self, data) -> bool:
        return isinstance(data, self._schema)


class MockTask(TaskProtocol):
    def __init__(self, name: str):
        self._name = name
        
    @property
    def name(self) -> str:
        return self._name
