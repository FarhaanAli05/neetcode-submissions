class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        """
        convert the tree to an adjacency list and maintain a statuses set containing UNVISITED, VISITING, and VISITED statuses for each node.
        a valid tree is one that does not contain any cycles. this is a cycle detection problem
        do a dfs, mark all traversed nodes as visiting and before you resolve your dfs, mark the nodes as visited
        UPDATED STRATEGY:
        we make the adjacency list undirected and double-sided. we keep track of the parent node as we traverse down a depth first search. we avoid revisiting a child's parent node because we keep track of that information. if we come across a node marked "VISITING" that's not the parent node, we return false.

        optimization: use a seen set instead of marking nodes as visited, unvisited, or visiting.

        tc: o(v+e)
        sc: o(v+e)
        """
        if not edges:
            return n == 1
        adj_list = {}
        seen = set()
        for edge in edges:
            adj_list[edge[0]] = []
            adj_list[edge[1]] = []
        for edge in edges:
            adj_list[edge[0]].append(edge[1])
            adj_list[edge[1]].append(edge[0])
        def dfs(node, parent):
            if node in seen:
                return False
            seen.add(node)
            if node in adj_list:
                for nei in adj_list[node]:
                    if nei == parent:
                        continue
                    if not dfs(nei, node):
                        return False
            return True
        if not dfs(edges[0][0], None):
            return False
        return len(seen) == n