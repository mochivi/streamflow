from typing import Protocol, runtime_checkable

@runtime_checkable
class TaskProtocol(Protocol):

    @property
    def name(self) -> str:
        ...