class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        """
        :type n: int
        :rtype: List[str]

        tc: o(n*4^(n))
        sc: o(n)
        """
        def validParenthesis(string):
            stack = []
            for i in range(len(string)):
                if string[i] == "(":
                    stack.append(string[i])
                elif string[i] == ")" and len(stack) > 0:
                    stack.pop()
                else:
                    return False
            if len(stack) != 0:
                return False
            else:
                return True

        res = []
        def backtrack(subset):
            if len(subset) == 2 * n:
                to_str = "".join(subset)
                if validParenthesis(to_str):
                    res.append(to_str)
                return
            subset.append("(")
            backtrack(subset)
            subset.pop()
            subset.append(")")
            backtrack(subset)
            subset.pop()
        backtrack([])
        return res