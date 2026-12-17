from typing import Optional


class ListNode:
    def __init__(self, val: int = 0, next: Optional["ListNode"] = None) -> None:
        self.val = val
        self.next = next


class Solution:
    def removeNthFromEnd(
        self, head: Optional[ListNode], n: int
    ) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        slow: Optional[ListNode] = dummy
        fast: Optional[ListNode] = dummy

        for _ in range(n + 1):
            if fast is not None:
                fast = fast.next

        while fast is not None and slow is not None:
            slow = slow.next
            fast = fast.next

        if slow is not None and slow.next is not None:
            slow.next = slow.next.next

        return dummy.next
