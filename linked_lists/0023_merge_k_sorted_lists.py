import heapq
from typing import List, Optional, Tuple


class ListNode:
    def __init__(self, val: int = 0, next: Optional["ListNode"] = None) -> None:
        self.val = val
        self.next = next


class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        heap: List[Tuple[int, int, ListNode]] = []
        for idx, node in enumerate(lists):
            if node is not None:
                heapq.heappush(heap, (node.val, idx, node))

        dummy = ListNode()
        tail = dummy

        while heap:
            _, idx, node = heapq.heappop(heap)
            tail.next = node
            tail = tail.next
            if node.next is not None:
                heapq.heappush(heap, (node.next.val, idx, node.next))

        return dummy.next
