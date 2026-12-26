class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        graph = {i: [] for i in range(numCourses)}
        for a, b in prerequisites:
            graph[a].append(b)
        
        path = set()
        done = set()
        output = []

        def dfs(course):
            if course in path:
                return False
            
            if course in done:
                return True

            path.add(course)
            for pre in graph[course]:
                if not dfs(pre):
                    return False
            path.remove(course)
            done.add(course)
            output.append(course)
            return True

        for c in range(numCourses):
            if not dfs(c):
                return []
        return output