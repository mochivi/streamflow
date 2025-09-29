from streamflow.connection.protocol import ConnectionProtocol

class ConnectionRegistry:
    def __init__(self) -> None:
        self.conns: dict[str, ConnectionProtocol] = {}

    def register(self, conn: ConnectionProtocol) -> None:
        self.conns[conn.id] = conn

    def get(self, id: str) -> ConnectionProtocol | None:
        for conn_id, conn in self.conns.items():
            if id == conn_id:
                return conn