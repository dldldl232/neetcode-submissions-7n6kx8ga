class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = {i: [] for i in range(n)}
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)
        
        output = 0
        visited = set()

        def dfs(node):
            visited.add(node)
            for pre in adj[node]:
                if pre not in visited:
                    dfs(pre)
            

        for c in range(n):
            if c not in visited:
                output += 1
                dfs(c)
        
        return output