class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        """
        :type grid: List[List[int]]
        :rtype: int

        traverse the graph until a 1 is found.
        do a dfs. maintain an external list data structure that keeps track of that dfs call's number of islands turned from 1 to 0 in its only 0 index. reset it to 0 on the next dfs call. the running max variable thats returned basically gets the running max from that list before it's turned to 0. turn each explored cell from 1 to 0.

        tc: o(n*m)
        sc: o(n*m)
        """
        n, m = len(grid), len(grid[0])
        def dfs(x,y):
            cur_area[0] += 1
            grid[x][y] = 0
            for dr, dc in [(1,0),(0,1),(-1,0),(0,-1)]:
                nr, nc = x + dr, y + dc
                if nr >= 0 and nr < n and nc >= 0 and nc < m and grid[nr][nc] == 1:
                    dfs(nr,nc)
        max_area = 0
        for i in range(n):
            for j in range(m):
                if grid[i][j] == 1:
                    cur_area = [0]
                    dfs(i,j)
                    max_area = max(max_area, cur_area[0])
        return max_area