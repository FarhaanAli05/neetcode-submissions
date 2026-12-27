class Solution:
    def solve(self, board: List[List[str]]) -> None:
        """
        :type board: List[List[str]]
        :rtype: None Do not return anything, modify board in-place instead.

        traverse through board. when you encounter an "O", do a bfs/dfs to ensure none of the Os are on the edge of the board. once you're sure of this, do another bfs and replace all Os with Xs. skip regions where even one of the X's is on the edge of the board.

        revised strategy:
        traverse through the borders of board. initialize a bad_seen set. add all coordinates on the edges into the bad_seen set. call bfs_disqualify() to do a bfs and add every single connected O node to the set. just one traversal.

        next, do a regular traversal through the board. everytime you encounter an O, call bfs to turn all of those Os into Xs. alternatively, just do a regular n*m tc traversal through the board and mark all Os as Xs.

        tc: o(n*m)
        sc: o(n*m)
        """
        n,m = len(board),len(board[0])
        def bfs(seen):
            while q:
                x,y = q.popleft()
                for dr,dc in [(1,0),(0,1),(-1,0),(0,-1)]:
                    nr,nc = x+dr,y+dc
                    if nr >= 0 and nr < n and nc >= 0 and nc < m and board[nr][nc] == "O" and (nr,nc) not in seen:
                        seen.add((nr,nc))
                        q.append((nr,nc))
        seen = set()
        q = deque()
        for i in range(n):
            if board[i][0] == "O" and (i,0) not in seen:
                q.append((i,0))
                seen.add((i,0))
        for i in range(m):
            if board[0][i] == "O" and (0,i) not in seen:
                q.append((0,i))
                seen.add((0,i))
        for i in range(n):
            if board[i][m-1] == "O" and (i,m-1) not in seen:
                q.append((i,m-1))
                seen.add((i,m-1))
        for i in range(m):
            if board[n-1][i] == "O" and (n-1,i) not in seen:
                q.append((n-1,i))
                seen.add((n-1,i))
        bfs(seen)
        for i in range(1,n-1):
            for j in range(1,m-1):
                if board[i][j] == "O" and (i,j) not in seen:
                    board[i][j] = "X"