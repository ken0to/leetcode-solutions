from typing import Dict, List, Optional


class Node:
    def __init__(
        self, val: int = 0, neighbors: Optional[List["Node"]] = None
    ) -> None:
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


class Solution:
    def cloneGraph(self, node: Optional[Node]) -> Optional[Node]:
        if node is None:
            return None

        clones: Dict[Node, Node] = {}

        def dfs(curr: Node) -> Node:
            if curr in clones:
                return clones[curr]

            copy = Node(curr.val)
            clones[curr] = copy
            for neighbor in curr.neighbors:
                copy.neighbors.append(dfs(neighbor))
            return copy

        return dfs(node)
