from typing import Optional


class ListNode:
    def __init__(self, x: int = 0, next: Optional["ListNode"] = None) -> None:
        self.val = x
        self.next = next


class Solution:
    def getIntersectionNode(
        self, headA: Optional[ListNode], headB: Optional[ListNode]
    ) -> Optional[ListNode]:
        if headA is None or headB is None:
            return None

        curr_a: Optional[ListNode] = headA
        curr_b: Optional[ListNode] = headB

        while curr_a is not curr_b:
            curr_a = curr_a.next if curr_a is not None else headB
            curr_b = curr_b.next if curr_b is not None else headA

        return curr_a
