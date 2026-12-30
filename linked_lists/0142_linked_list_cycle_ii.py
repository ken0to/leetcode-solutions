from typing import Optional


class ListNode:
    def __init__(self, x: int = 0, next: Optional["ListNode"] = None) -> None:
        self.val = x
        self.next = next


class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        slow = head
        fast = head

        while fast is not None and fast.next is not None:
            assert slow is not None
            slow = slow.next
            fast = fast.next.next
            if slow is fast:
                entry = head
                while entry is not slow:
                    assert entry is not None and slow is not None
                    entry = entry.next
                    slow = slow.next
                return entry

        return None
