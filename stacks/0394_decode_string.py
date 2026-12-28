from typing import List, Tuple


class Solution:
    def decodeString(self, s: str) -> str:
        stack: List[Tuple[List[str], int]] = []
        curr: List[str] = []
        k = 0

        for ch in s:
            if ch.isdigit():
                k = k * 10 + int(ch)
            elif ch == "[":
                stack.append((curr, k))
                curr = []
                k = 0
            elif ch == "]":
                prev, repeat = stack.pop()
                prev.append("".join(curr) * repeat)
                curr = prev
            else:
                curr.append(ch)

        return "".join(curr)
