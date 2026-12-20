from typing import List, Set, Tuple


class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        if not heights or not heights[0]:
            return []

        rows, cols = len(heights), len(heights[0])
        pacific: Set[Tuple[int, int]] = set()
        atlantic: Set[Tuple[int, int]] = set()

        def dfs(r: int, c: int, visited: Set[Tuple[int, int]], prev_height: int) -> None:
            if (
                r < 0
                or r >= rows
                or c < 0
                or c >= cols
                or (r, c) in visited
                or heights[r][c] < prev_height
            ):
                return

            visited.add((r, c))
            curr = heights[r][c]
            dfs(r + 1, c, visited, curr)
            dfs(r - 1, c, visited, curr)
            dfs(r, c + 1, visited, curr)
            dfs(r, c - 1, visited, curr)

        for c in range(cols):
            dfs(0, c, pacific, heights[0][c])
            dfs(rows - 1, c, atlantic, heights[rows - 1][c])

        for r in range(rows):
            dfs(r, 0, pacific, heights[r][0])
            dfs(r, cols - 1, atlantic, heights[r][cols - 1])

        return [[r, c] for r, c in sorted(pacific & atlantic)]
