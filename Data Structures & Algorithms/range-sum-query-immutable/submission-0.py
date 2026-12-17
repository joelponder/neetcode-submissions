class NumArray:

    def __init__(self, nums: List[int]):
        cum = 0
        self.prefix = [0] * len(nums)
        for x in range(len(nums)):
            cum += nums[x]
            self.prefix[x] = cum

    def sumRange(self, left: int, right: int) -> int:
        if left  - 1 < 0:
            left = 0
        else:
            left = self.prefix[left -1]
        return self.prefix[right] - left


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)