class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = {i: [] for i in range(numCourses)}
        for a, b in prerequisites:
            graph[a].append(b)

        """
        graph = {
            0: [1],
            1: [0]
        }
        """

        path = set()

        def dfs(i):
            # check for cycle
            if i in path:
                return False

            # no prereq
            if graph[i] == []:
                return True
            
            # recursion
            path.add(i)
            for pre in graph[i]:
                if not dfs(pre):
                    return False
            path.remove(i)
            graph[i] = []
            return True
        
        for c in range(numCourses):
            if not dfs(c):
                return False
        
        return True
