class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        """
        :type nums: List[int]
        :rtype: List[List[int]]

        tc: o(n*n!)
        sc: o(n)
        """
        res = []
        seen = set()
        def backtrack(subset):
            if len(subset) == len(nums):
                res.append(subset[:])
                return
            for num in nums:
                if num in seen:
                    continue
                seen.add(num)
                subset.append(num)
                backtrack(subset)
                seen.remove(subset.pop())
        backtrack([])
        return res