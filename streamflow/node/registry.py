from streamflow.node.protocol import NodeProtocol

class NodeRegistry:
    def __init__(self) -> None:
        self.nodes: dict[str, NodeProtocol] = {}

    def register(self, node: NodeProtocol) -> None:
        self.nodes[node.name] = node

    def get(self, name: str) -> NodeProtocol | None:
        for node_name, node in self.nodes.items():
            if name == node_name:
                return node