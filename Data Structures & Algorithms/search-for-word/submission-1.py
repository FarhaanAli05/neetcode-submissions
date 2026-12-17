from collections import Counter

class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        """
        :type board: List[List[str]]
        :type word: str
        :rtype: bool

        search each item in the grid by row then column. as soon as a letter matches with the first letter in word, do a dfs. check all adjacent paths in bounds if it matches the next letter in word. and so on. if you hit a wrong path, start undoing your trail. use a backtracking template by checking an adjacent cell, calling backtrack to process, then popping. if the pointer on word is at the last letter and it matches with the pointer in board, return true. if you iterate through all of word search without a match, return false.

        tc: o(n*m*4^L)
        sc: o(L)
        """
        board_freq = Counter(board[0])
        for i in range(1, len(board)):
            board_freq += Counter(board[i])
        word_freq = Counter(word)
        for letter in word_freq:
            if word_freq[letter] > board_freq[letter]:
                return False
        n, m = len(board), len(board[0])
        def dfs(i, j, ptr, seen):
            if board[i][j] == word[ptr] and ptr == len(word) - 1:
                return True
            elif board[i][j] != word[ptr]:
                return False
            for dr, dc in [(1,0),(0,1),(-1,0),(0,-1)]:
                nr, nc = i + dr, j + dc
                if nr >= 0 and nr < n and nc >= 0 and nc < m and (nr,nc) not in seen:
                    seen.add((nr,nc))
                    if dfs(nr, nc, ptr + 1, seen):
                        return True
                    seen.remove((nr,nc))
                else:
                    continue
            return False
        for i in range(n):
            for j in range(m):
                if board[i][j] == word[0]:
                    if dfs(i, j, 0, {(i,j)}):
                        return True
        return False