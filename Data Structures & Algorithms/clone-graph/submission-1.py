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

        step 1: convert the adjacency list into a dictionary using dfs
        step 2: iterate through the dictionary and connect nodes (keys) to their neighbors (values)

        tc: o(v+e)
        sc: o(v+e)
        """
        if not node:
            return
        adj_list = defaultdict(list)
        stack = [node]
        seen = set()
        while stack:
            popped = stack.pop()
            if popped:
                seen.add(popped)
                for nei in popped.neighbors:
                    if nei not in seen:
                        adj_list[popped].append(nei)
                        adj_list[nei].append(popped)
                        stack.append(nei)
        # map the old node references to newly created references
        # iterate through the old adjacency list and iterate through its neighbors
        # for each neighbour, append the new node's empty list of neighbors the new version of the old neighbour
        # at the end return the param node mapped to its new version
        if not adj_list:
            return Node(val=node.val, neighbors=None)
        old_to_new = {}
        for old_node in adj_list:
            old_to_new[old_node] = Node(val=old_node.val)
        for old_node, old_neis in adj_list.items():
            new_ref = old_to_new[old_node]
            for old_nei in old_neis:
                if not new_ref.neighbors:
                    new_ref.neighbors = []
                new_ref.neighbors.append(old_to_new[old_nei])
        return old_to_new[node]