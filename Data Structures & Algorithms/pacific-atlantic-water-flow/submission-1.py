from collections import deque

class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        """
        :type heights: List[List[int]]
        :rtype: List[List[int]]

        logic: multi-source bfs
        we add each of the cells bordering the pacific ocean into a queue and perform a single bfs with that queue. we want to determine which cells are covered by that bfs
        do the same for the atlantic ocean.
        at the end, we want to intersect the cells reached by both the atlantic and pacific ocean border cells

        tc: o(n*m)
        sc: o(n*m)
        """
        pacific_res = []
        atlantic_res = []
        n,m = len(heights), len(heights[0])
        def bfs(ocean):
            while q:
                x,y = q.popleft()
                for dr,dc in [(1,0),(0,1),(-1,0),(0,-1)]:
                    nr,nc = x+dr, y+dc
                    if nr >= 0 and nr < n and nc >= 0 and nc < m and (nr,nc) not in seen and heights[nr][nc] >= heights[x][y]:
                        q.append((nr,nc))
                        seen.add((nr,nc))
                        ocean.append((nr,nc))
        q = deque()
        seen = set()
        for i in range(n):
            q.append((i,0))
            seen.add((i,0))
            pacific_res.append((i,0))
        for i in range(1,m):
            q.append((0,i))
            seen.add((0,i))
            pacific_res.append((0,i))
        bfs(pacific_res)
        q = deque()
        seen = set()
        for i in range(n):
            q.append((i,m-1))
            seen.add((i,m-1))
            atlantic_res.append((i,m-1))
        for i in range(m-1):
            q.append((n-1,i))
            seen.add((n-1,i))
            atlantic_res.append((n-1,i))
        bfs(atlantic_res)
        common = list(set(pacific_res) & set(atlantic_res))
        return [list(coord) for coord in common]