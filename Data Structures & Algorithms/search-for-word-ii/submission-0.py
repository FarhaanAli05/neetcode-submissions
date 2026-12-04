class Solution:
    def __init__(self):
        self.trie = {}
    
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        """
        :type board: List[List[str]]
        :type words: List[str]
        :rtype: List[str]

        logic: turn each word in words into a single trie, start iterating through each node in the board. as soon as a node is IN the trie (head), you must trigger a depth first search. check all adjacent nodes one by one and do a depth first search in each. if one of them returns True (the end is reached), then that word is added to the output list. if ALL of the adjacent nodes return False (no end is reached), then we must skip this letter and iterate through the rest of the board.

        tc: o(n*m*4^l), l is the length of the longest word
        sc: o(t+l), t is the total number of characters stored in trie, l is the length of the longest word
        """
        def dfs(i, j, head, potential_word, seen):
            if "*end*" in head:
                head.pop("*end*")
                res.append("".join(potential_word))
            for dr, dc in [(1,0),(0,1),(-1,0),(0,-1)]:
                nr = i + dr
                nc = j + dc
                if nr < 0 or nr >= n or nc < 0 or nc >= m or (nr,nc) in seen:
                    continue
                if board[nr][nc] in head:
                    potential_word.append(board[nr][nc])
                    seen.add((nr,nc))
                    dfs(nr, nc, head[board[nr][nc]], potential_word, seen)
            potential_word.pop()
            seen.remove((i,j))
        
        for word in words:
            head = self.trie
            for letter in word:
                if letter not in head:
                    head[letter] = {}
                head = head[letter]
            head["*end*"] = True
        res = []
        head = self.trie
        n, m = len(board), len(board[0])
        for i in range(n):
            for j in range(m):
                if board[i][j] in head:
                    potential_word = [board[i][j]]
                    seen = {(i,j)}
                    dfs(i, j, head[board[i][j]], potential_word, seen)
        return res