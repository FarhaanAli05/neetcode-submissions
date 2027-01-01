class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        """
        dfs method:
        convert edges into an adjacency list. for loop through all the nodes in adj_list and count the number of dfs operations that actually explore new graphs
        """
        adj_list = {}
        for edge in edges:
            adj_list[edge[0]] = []
            adj_list[edge[1]] = []
        for edge in edges:
            adj_list[edge[0]].append(edge[1])
            adj_list[edge[1]].append(edge[0])
        seen = set()
        count = 0
        def dfs(node):
            if node in seen:
                return True
            seen.add(node)
            if node in adj_list:
                for nei in adj_list[node]:
                    if not dfs(nei):
                        return False
            return True
        for edge in adj_list:
            if edge in seen:
                continue
            dfs(edge)
            count += 1
        for i in range(n):
            if i not in seen:
                count += 1
        return count