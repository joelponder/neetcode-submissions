class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        L = 0
        sub = 0
        out = len(nums)
        for R in range(len(nums)):
            sub += nums[R]
            while sub >= target:
                out = min(R-L+1, out)
                sub -= nums[L]
                L += 1
        if out == len(nums) and sum(nums) < target:
            return 0
        return out