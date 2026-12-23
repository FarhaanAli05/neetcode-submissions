class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        """
        :type grid: List[List[str]]
        :rtype: int

        do a dfs. turn 1s to 0s and increment a counter. return that counter at the end.

        tc: o(n*m)
        sc: o(n*m)
        """
        def dfs(x,y):
            grid[x][y] = "0"
            for dr, dc in [(1,0),(0,1),(-1,0),(0,-1)]:
                nr, nc = x + dr, y + dc
                if nr >= 0 and nr < len(grid) and nc >= 0 and nc < len(grid[0]) and grid[nr][nc] == "1":
                    dfs(nr,nc)
        counter = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == "1":
                    counter += 1
                    dfs(i,j)
        return counter