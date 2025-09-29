from typing import Callable

from .protocol import TaskProtocol
from .config import TaskConfig


class BaseTask(TaskProtocol):
    def __init__(
        self,
        name: str,
        func: Callable,
        config: TaskConfig,
        retry_policy: None = None
    ) -> None:
        self._name: str = name
        self.func: Callable = func
        self.config: TaskConfig = config
        self.retry_policy = retry_policy

    @property
    def name(self) -> str:
        return self._name

    def __repr__(self) -> str:
        return super().__repr__()

class StreamingTask(BaseTask):
    pass