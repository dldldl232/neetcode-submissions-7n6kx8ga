class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n-1:
            return False
            
        adj = {i: [] for i in range(n)}
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)
        
        connected = set()

        def dfs(i, prev):
            connected.add(i)
            
            for nei in adj[i]:
                if nei == prev:
                    continue
            
                if nei in connected:
                    return False
                
                if not dfs(nei, i):
                    return False
            
            return True
        
        
        if not dfs(0, -1):
            return False
        
        return len(connected) == n
        
            
            