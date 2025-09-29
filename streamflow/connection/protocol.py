from typing import Protocol, runtime_checkable, Any

@runtime_checkable
class ConnectionProtocol(Protocol):
    
    @property
    def id(self) -> str:
        ...

@runtime_checkable
class BufferProtocol(Protocol):
    def get(self) -> Any:
        ...
    
    def put(self, msg: Any) -> None:
        ...