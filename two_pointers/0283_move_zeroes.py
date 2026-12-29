from typing import List


class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        insert_pos = 0
        for i, val in enumerate(nums):
            if val != 0:
                nums[insert_pos], nums[i] = nums[i], nums[insert_pos]
                insert_pos += 1
