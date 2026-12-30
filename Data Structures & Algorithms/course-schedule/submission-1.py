class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        """
        :type numCourses: int
        :type prerequisites: List[List[int]]
        :rtype: bool

        convert prerequisites into an adjacency list
        do a dfs through the adjacency list. mark every single number as either: unvisited, visiting, or visited through another hash map. when you hit a certain dfs branch and you complete it, resolve all visited nodes as visited before returning. if you are in the middle of exploring a dfs branch and come across a visiting node, return false.

        tc: o(v+e)
        sc: o(v+e)
        """
        if not prerequisites:
            return True
        unique_courses = {}
        adj_list = {prereq[0]: [] for prereq in prerequisites}
        for prereq in prerequisites:
            adj_list[prereq[0]].append(prereq[1])
            unique_courses[prereq[0]] = "UNVISITED"
            unique_courses[prereq[1]] = "UNVISITED"
        def dfs(node):
            if unique_courses[node] == "VISITED":
                return True
            if unique_courses[node] == "VISITING":
                return False
            unique_courses[node] = "VISITING"
            for nei in adj_list[node]:
                if nei in adj_list:
                    if not dfs(nei):
                        return False
            unique_courses[node] = "VISITED"
            return True
        for course in adj_list:
            if not dfs(course):
                return False
        return True