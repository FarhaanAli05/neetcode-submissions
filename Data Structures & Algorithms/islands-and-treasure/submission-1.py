from collections import deque

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        """
        logic:
        iterate through the grid in o(n*m). when you encounter a 0, do a bfs and replace every nonzero non negative one cell with the distance from the 0. precisely, the minimum distance. when you encounter another 0, repeat the same thing but this time every nonzero non negative one cell must be replaced by the shortest distance calculated from the 0 (do a bfs). repeat.

        alternate approach: enqueue all zero nodes and do a single bfs. when you do a bfs, you process each zero's neighbours and sequentially mark each nonzero non negative one node with its parent's distance + 1.

        tc: o(n*m)
        sc: o(n*m)
        """
        n, m = len(grid), len(grid[0])
        def bfs():
            while q:
                x,y = q.popleft()
                for dr,dc in [(1,0),(0,1),(-1,0),(0,-1)]:
                    nr,nc = x+dr, y+dc
                    if nr >= 0 and nr < n and nc >= 0 and nc < m and (nr,nc) not in seen and grid[nr][nc] != -1:
                        grid[nr][nc] = grid[x][y] + 1
                        q.append((nr,nc))
                        seen.add((nr,nc))

        q = deque()
        seen = set()
        for i in range(n):
            for j in range(m):
                if grid[i][j] == 0:
                    seen.add((i,j))
                    q.append((i,j))
        bfs()