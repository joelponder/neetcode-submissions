class NumArray:

    def __init__(self, nums: List[int]):
        cum = 0
        self.prefix = [0] * (len(nums) + 1)
        for x in range(len(nums)):
            cum += nums[x]
            self.prefix[x + 1] = cum

    def sumRange(self, left: int, right: int) -> int:
        return self.prefix[right + 1] - self.prefix[left]


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)