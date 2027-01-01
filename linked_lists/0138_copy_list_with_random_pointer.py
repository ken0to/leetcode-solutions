from typing import Optional


class Node:
    def __init__(
        self,
        x: int,
        next: Optional["Node"] = None,
        random: Optional["Node"] = None,
    ) -> None:
        self.val = int(x)
        self.next = next
        self.random = random


class Solution:
    def copyRandomList(self, head: Optional[Node]) -> Optional[Node]:
        if head is None:
            return None

        curr = head
        while curr is not None:
            copy = Node(curr.val, curr.next)
            curr.next = copy
            curr = copy.next

        curr = head
        while curr is not None:
            if curr.random is not None and curr.next is not None:
                curr.next.random = curr.random.next
            curr = curr.next.next if curr.next is not None else None

        dummy = Node(0)
        copy_curr = dummy
        curr = head
        while curr is not None:
            copy = curr.next
            curr.next = copy.next if copy is not None else None
            copy_curr.next = copy
            if copy is not None:
                copy_curr = copy
            curr = curr.next

        return dummy.next
