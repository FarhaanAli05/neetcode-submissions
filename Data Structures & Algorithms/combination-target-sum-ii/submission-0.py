class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        """
        :type candidates: List[int]
        :type target: int
        :rtype: List[List[int]]

        tc: o(n * 2^n)
        sc: o(n)
        """
        candidates.sort()
        res = []
        def backtrack(i, total, subset):
            if i == len(candidates) or total >= target:
                if total == target:
                    res.append(subset[:])
                return
            total += candidates[i]
            subset.append(candidates[i])
            backtrack(i+1, total, subset)
            total -= subset.pop()
            while i+1 < len(candidates) and candidates[i] == candidates[i+1]:
                i += 1
            backtrack(i+1, total, subset)
        backtrack(0, 0, [])
        return res