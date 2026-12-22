class Solution:
    def partition(self, s: str) -> List[List[str]]:
        """
        :type s: str
        :rtype: List[List[str]]
        """
        def isValidPalindrome(s, l, r):
            while l < r:
                if s[l] != s[r]:
                    return False
                l += 1
                r -= 1
            return True
        res = []
        comb = []
        def dfs(i):
            # complete solution: when i >= len(s)
            if i >= len(s):
                res.append(comb[:])
                return
            # choices: every next partitioned substring that's a valid palindrome
            for j in range(i, len(s)):
                if isValidPalindrome(s, i, j):
                    comb.append(s[i:j+1])
                    dfs(j+1)
                    comb.pop()
        dfs(0)
        return res