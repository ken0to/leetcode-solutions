import heapq
from collections import defaultdict
from typing import List


class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        graph: dict[int, list[tuple[int, int]]] = defaultdict(list)
        for u, v, w in times:
            graph[u].append((v, w))

        dist: dict[int, int] = {}
        heap: list[tuple[int, int]] = [(0, k)]

        while heap:
            elapsed, node = heapq.heappop(heap)
            if node in dist:
                continue
            dist[node] = elapsed
            for neighbor, weight in graph[node]:
                if neighbor not in dist:
                    heapq.heappush(heap, (elapsed + weight, neighbor))

        if len(dist) != n:
            return -1
        return max(dist.values())
