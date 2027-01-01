import heapq
from collections import defaultdict

class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        graph = defaultdict(list)
        for u, v, t in times:
            graph[u].append((v, t))

        heap = [(0, k)]
        visited = set()
        result = 0

        while heap:
            time, node = heapq.heappop(heap)
            if node in visited:
                continue
            visited.add(node)
            result = time

            for nei, t in graph[node]:
                if nei not in visited:
                    heapq.heappush(heap, (time+t, nei))
        
        if len(visited) < n:
            return -1
        return result

        