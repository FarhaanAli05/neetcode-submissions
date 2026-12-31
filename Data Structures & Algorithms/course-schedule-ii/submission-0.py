class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        """
        :type numCourses: int
        :type prerequisites: List[List[int]]
        :rtype: List[int]

        create an adjacency list of prerequisites.
        do dfs on the adj_list.
        create a hash set that keeps track of the visiting state of all unique courses: UNVISITED, VISITING, VISITED -- this is for cycle detection. return false in the helper then an empty array if the dfs returns false.
        
        before you mark a node as visited, add it to the result list so that you mark the progression of courses in sequence. courses that need to be taken that aren't included in prerequisites can be added in any order to res.

        tc: o(v+e)
        sc: o(v+e)
        """
        adj_list = {prereq[0]: [] for prereq in prerequisites}
        status = {}
        res = []
        for prereq in prerequisites:
            adj_list[prereq[0]].append(prereq[1])
            status[prereq[0]] = "UNVISITED"
            status[prereq[1]] = "UNVISITED"
        def dfs(course):
            if status[course] == "VISITING":
                return False
            elif status[course] == "VISITED":
                return True
            status[course] = "VISITING"
            if course in adj_list:
                for nei in adj_list[course]:
                    if not dfs(nei):
                        return False
            res.append(course)
            status[course] = "VISITED"
            return True
        for course in adj_list:
            if not dfs(course):
                return []
        for i in range(numCourses):
            if i not in status:
                res.append(i)
        return res