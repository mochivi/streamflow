from typing import Callable

from .protocol import TaskProtocol
from .task import StreamingTask
from .config import TaskConfig

# Task factory
def make_task(
    name: str,
    func: Callable,
    config: TaskConfig,
    kind: str = "default"
) -> TaskProtocol:
    match kind:
        case "default":
            return StreamingTask(name=name, func=func, config=config)
    raise ValueError(f"Unsupported task kind: {kind}")

__all__ = [
    "TaskProtocol",
    "TaskConfig",
    "make_task",
]