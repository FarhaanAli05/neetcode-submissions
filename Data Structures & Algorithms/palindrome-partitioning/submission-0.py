class Solution:
    def partition(self, s: str) -> List[List[str]]:
        """
        :type s: str
        :rtype: List[List[str]]

        logic: iterate through s. include the first letter and the next until the end one letter at a time. backtrack and now decide to include larger chunks of the remaining letters. each depth plunge is its own partition subarray. each partition subarray gets added to res.

        tc: o(n*2^n)
        sc: o(n)
        """
        def isValidPalindrome(l, r, s):
            while l < r:
                if s[l] != s[r]:
                    return False
                l += 1
                r -= 1
            return True
        res = []
        part = []
        def dfs(i):
            if i >= len(s):
                res.append(part[:])
                return
            for j in range(i, len(s)):
                if isValidPalindrome(i, j, s):
                    part.append(s[i:j+1])
                    dfs(j+1)
                    part.pop()
        dfs(0)
        return res