class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        """
        :type digits: str
        :rtype: List[str]

        tc: o(n*4^n)
        sc: o(n)
        """
        if not digits:
            return []
        mapping = {2: ["a","b","c"], 3: ["d","e","f"], 4: ["g","h","i"], 5: ["j","k","l"], 6: ["m","n","o"], 7: ["p","q","r","s"], 8: ["t","u","v"], 9: ["w","x","y","z"]}
        res = []
        comb = []
        def backtrack(i):
            # when do i reach a complete answer?
            # ans: when i reaches the length of digits
            if i >= len(digits):
                res.append("".join(comb))
                return
            # what choices do i have?
            # ans: each value in mapping from digits
            for j in mapping[int(digits[i])]:
                comb.append(j)
                backtrack(i+1)
                comb.pop()
        backtrack(0)
        return res