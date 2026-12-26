"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        """
        :type node: Node
        :rtype: Node

        logic: iterative dfs where you iterate through old nodes and their neighbours and create a new adjacency list via an old_to_new node reference dictionary map. you map old nodes to their new nodes including their neighbours and define new entries in the map if it doesn't exist.

        tc: o(v+e)
        sc: o(v+e)
        """
        if not node:
            return
        stack = [node]
        old_to_new = {}
        while stack:
            popped = stack.pop()
            if popped not in old_to_new:
                old_to_new[popped] = Node(val=popped.val)
            new_ref = old_to_new[popped]
            if popped:
                for nei in popped.neighbors:
                    if nei not in old_to_new:
                        old_to_new[nei] = Node(val=nei.val)
                        stack.append(nei)
                    new_ref.neighbors.append(old_to_new[nei])
        return old_to_new[node]