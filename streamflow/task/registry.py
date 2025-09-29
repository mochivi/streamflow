from typing import Callable

from .task import TaskProtocol, StreamingTask
from .config import TaskConfig

class TaskRegistry:
    def __init__(self) -> None:
        self.tasks = {}

    def register(self, task: TaskProtocol) -> None:
        ...

    def get(self, task: str) -> TaskProtocol:
        ...

    def list(self) -> dict:
        return self.tasks

    def discover(self, module: str, recursive: bool = False) -> dict:
        """Discover tasks in a given module"""
        ...

# # Decorator task registration function
# def streaming_task(
#     name: str,
#     input_schema: dict,
#     output_schema: dict,
#     config: TaskConfig,
#     retry_policy: None = None
# ) -> Callable[..., TaskProtocol]:
#     def decorator(func: Callable[[dict], dict]):
#         return StreamingTask(
#             name=name,
#             func=func,
#             config=config,
#             retry_policy=retry_policy,
#         )
#     return decorator