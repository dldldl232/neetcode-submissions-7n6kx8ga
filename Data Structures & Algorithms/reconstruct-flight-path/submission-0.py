from collections import defaultdict

class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        graph = defaultdict(list)
        for src, dst in sorted(tickets, reverse=True):
            graph[src].append(dst)

        route = []

        def dfs(airport):
            while graph[airport]:
                nxt = graph[airport].pop()   # smallest unused
                dfs(nxt)
            route.append(airport)            # post-order

        dfs("JFK")
        return route[::-1]