from collections import deque
from typing import List


class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        window: deque[int] = deque()
        result: list[int] = []

        for i, num in enumerate(nums):
            while window and window[0] <= i - k:
                window.popleft()
            while window and nums[window[-1]] <= num:
                window.pop()
            window.append(i)
            if i >= k - 1:
                result.append(nums[window[0]])

        return result
