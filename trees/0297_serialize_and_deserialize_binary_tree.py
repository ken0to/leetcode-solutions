from collections import deque
from typing import List, Optional


class TreeNode:
    def __init__(
        self,
        val: int = 0,
        left: Optional["TreeNode"] = None,
        right: Optional["TreeNode"] = None,
    ) -> None:
        self.val = val
        self.left = left
        self.right = right


class Codec:
    def serialize(self, root: Optional[TreeNode]) -> str:
        if root is None:
            return ""

        tokens: List[str] = []
        queue: deque[Optional[TreeNode]] = deque([root])
        while queue:
            node = queue.popleft()
            if node is None:
                tokens.append("#")
            else:
                tokens.append(str(node.val))
                queue.append(node.left)
                queue.append(node.right)

        return ",".join(tokens)

    def deserialize(self, data: str) -> Optional[TreeNode]:
        if not data:
            return None

        tokens = data.split(",")
        root = TreeNode(int(tokens[0]))
        queue: deque[TreeNode] = deque([root])
        idx = 1

        while queue and idx < len(tokens):
            node = queue.popleft()
            if tokens[idx] != "#":
                node.left = TreeNode(int(tokens[idx]))
                queue.append(node.left)
            idx += 1

            if idx < len(tokens) and tokens[idx] != "#":
                node.right = TreeNode(int(tokens[idx]))
                queue.append(node.right)
            idx += 1

        return root
