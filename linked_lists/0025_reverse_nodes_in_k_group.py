from typing import Optional


class ListNode:
    def __init__(self, val: int = 0, next: Optional["ListNode"] = None) -> None:
        self.val = val
        self.next = next


class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        group_prev = dummy

        while True:
            kth = self._get_kth(group_prev, k)
            if kth is None:
                break

            group_next = kth.next
            prev: Optional[ListNode] = group_next
            curr = group_prev.next

            while curr is not group_next:
                assert curr is not None
                nxt = curr.next
                curr.next = prev
                prev = curr
                curr = nxt

            group_tail = group_prev.next
            group_prev.next = kth
            assert group_tail is not None
            group_prev = group_tail

        return dummy.next

    def _get_kth(self, node: Optional[ListNode], k: int) -> Optional[ListNode]:
        curr = node
        while curr is not None and k > 0:
            curr = curr.next
            k -= 1
        return curr
