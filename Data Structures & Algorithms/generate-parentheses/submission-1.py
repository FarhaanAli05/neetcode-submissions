class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        """
        :type n: int
        :rtype: List[str]

        tc: o(n*4^n)
        sc: o(n)
        """
        res = []
        def backtrack(subset, counter):
            if len(subset) == 2 * n:
                to_str = "".join(subset)
                res.append(to_str)
                return
            if counter["("] < n:
                subset.append("(")
                counter["("] += 1
                backtrack(subset, counter)
                counter[subset.pop()] -= 1
            if counter[")"] < counter["("]:
                subset.append(")")
                counter[")"] += 1
                backtrack(subset, counter)
                counter[subset.pop()] -= 1
        backtrack([], Counter())
        return res