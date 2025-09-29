from multiprocessing import Queue as MPQueue
from queue import Queue as ThreadQueue
from asyncio import Queue as AsyncQueue
from typing import Any

from streamflow.connection.protocol import BufferProtocol

class Message:
    def __init__(self, msg: Any) -> None:
        self.msg = msg

class ProcessBuffer(BufferProtocol):
    def __init__(self, buffer_size: int):
        self.queue: MPQueue[Message] = MPQueue(buffer_size)
    
    def get(self) -> Any:
        return self.queue.get()
    
    def put(self, msg: Any) -> None:
        self.queue.put(msg)

class ThreadBuffer(BufferProtocol):
    def __init__(self, buffer_size: int):
        self.queue: ThreadQueue[Message] = ThreadQueue(buffer_size)
    
    def get(self) -> Any:
        return self.queue.get()
    
    def put(self, msg: Any) -> None:
        self.queue.put(msg)

class AsyncBuffer(BufferProtocol):
    def __init__(self, buffer_size: int):
        self.queue: AsyncQueue[Message] = AsyncQueue(buffer_size)
    
    def get(self) -> Any:
        import asyncio
        loop = asyncio.get_event_loop()
        loop.run_until_complete(self.queue.get())
    
    def put(self, msg: Any) -> None:
        import asyncio
        loop = asyncio.get_event_loop()
        loop.run_until_complete(self.queue.put(msg))

def create_buffer(buffer_size: int, queue_kind: str) -> BufferProtocol:
    match queue_kind:
        case "process":
            return ProcessBuffer(buffer_size)
        case "thread":
            return ThreadBuffer(buffer_size)
        case _:
            return AsyncBuffer(buffer_size)