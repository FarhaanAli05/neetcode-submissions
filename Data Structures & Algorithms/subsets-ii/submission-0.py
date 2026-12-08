from collections import Counter

class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        """
        :type nums: List[int]
        :rtype: List[List[int]]

        tc: o(n * 2^n)
        sc: o(n)
        """
        res = []
        nums.sort()
        def backtrack(i, subset):
            if i == len(nums):
                res.append(subset[:])
                return
            subset.append(nums[i])
            backtrack(i+1, subset)
            while i+1 < len(nums) and nums[i+1] == nums[i]:
                i += 1
            subset.pop()
            backtrack(i+1, subset)
        backtrack(0, [])
        return res