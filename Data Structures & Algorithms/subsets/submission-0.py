class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        """
        :type nums: List[int]
        :rtype: List[List[int]]

        tc: o(n * 2^n)
        sc: o(n)
        """
        res = []
        subset = []
        def backtracking(i):
            if i == len(nums):
                res.append(subset[:])
                return
            subset.append(nums[i])
            backtracking(i+1)
            subset.pop()
            backtracking(i+1)
        backtracking(0)
        return res