class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[List[int]]

        tc: o(d*2^(n+d)), n is the number of nums, d is t/m where t is the target and m is the smallest candidate
        sc: o(n+d)
        """
        res = []
        def backtrack(i, summ, subset):
            if summ >= target or i == len(nums):
                if summ == target:
                    res.append(subset[:])
                    subset = []
                return
            subset.append(nums[i])
            summ += nums[i]
            backtrack(i, summ, subset)
            subset.pop()
            summ -= nums[i]
            backtrack(i+1, summ, subset)
        backtrack(0, 0, [])
        return res