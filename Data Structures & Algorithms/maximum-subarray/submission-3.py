class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        cur = 0
        glob_max = cur
        for x in nums:
            cur = max(cur, 0)
            cur += x
            glob_max = max(glob_max, cur)
        if glob_max == 0:
            glob_max = min(max(nums), glob_max)
        return glob_max

        