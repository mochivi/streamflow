from typing import Callable

from .task import TaskProtocol, StreamingTask
from .config import TaskConfig

class TaskRegistry:
    def __init__(self) -> None:
        self.tasks = {}

    def register(self, task: TaskProtocol) -> None:
        self.tasks[task.name] = task

    def get(self, task: str) -> TaskProtocol | None:
        try:
            return self.tasks[task]
        except KeyError:
            return None

    def list(self) -> dict:
        return self.tasks

    def discover(self, module: str, recursive: bool = False) -> dict:
        """Discover tasks in a given module"""
        ...