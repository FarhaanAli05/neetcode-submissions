class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        """
        :type grid: List[List[int]]
        :rtype: int

        logic: do a traversal until you find a cell with 2.
        actually, find all cells with a 2 and add their coordinates to a deque
        do a bfs (multi-source start) and replace all adjacent cells with 2. count the number of iterations until all cells have a 2.

        initially check if there are any nonzero cells which don't have any adjacent nonzero cells. if there are, return -1

        maybe track the distance from the source in a tuple and add that to a data structure. the distance accumilates and you return the greatest distance at the end.

        revised strategy: store the minutes in the queue and increment it for every 4 adjacent cell check. that minutes counter gets returned from the bfs function.

        tc: o(6*(n*m))
        sc: o(n*m)
        """
        n, m = len(grid), len(grid[0])
        def bfs():
            while q:
                x,y,counter = q.popleft()
                for dr,dc in [(1,0),(0,1),(-1,0),(0,-1)]:
                    nr,nc = dr+x, dc+y
                    if nr >= 0 and nr < n and nc >= 0 and nc < m and grid[nr][nc] != 0 and grid[nr][nc] != 2 and (nr,nc) not in seen:
                        seen.add((nr,nc))
                        q.append((nr,nc,counter+1))
                        grid[nr][nc] = 2
                if not q:
                    return counter
            return 0
        q = deque()
        seen = set()
        for i in range(n):
            for j in range(m):
                if grid[i][j] == 2:
                    seen.add((i,j))
                    q.append((i,j,0))
        res = bfs()
        for i in range(n):
            for j in range(m):
                if grid[i][j] == 1:
                    return -1
        return res