from typing import List


class Solution:
    def rob(self, nums: List[int]) -> int:
        prev2 = 0
        prev1 = 0
        for amount in nums:
            prev2, prev1 = prev1, max(prev1, prev2 + amount)
        return prev1
