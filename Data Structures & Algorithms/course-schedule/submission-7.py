class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = {i: [] for i in range(numCourses)}

        for a, b in prerequisites:
            graph[a].append(b)
        
        path = set()

        def dfs(course):
            if course in path:
                return False
            
            # no prereq
            if graph[course] == []:
                return True
            
            path.add(course) # check that visited
            for pre in graph[course]:
                if not dfs(pre):
                    return False
            path.remove(course)
            graph[course] = []
            return True
            
        for c in range(numCourses):
            if not dfs(c):
                return False
        
        return True
        
