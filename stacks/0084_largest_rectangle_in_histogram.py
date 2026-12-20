from typing import List


class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack: List[int] = []
        max_area = 0
        n = len(heights)

        for i in range(n + 1):
            curr_h = heights[i] if i < n else 0
            while stack and heights[stack[-1]] >= curr_h:
                h = heights[stack.pop()]
                width = i if not stack else i - stack[-1] - 1
                max_area = max(max_area, h * width)
            stack.append(i)

        return max_area
