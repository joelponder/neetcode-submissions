class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        window = set()
        for x in range(-k, len(nums)-k):
            if len(window) > k:
                window.remove(nums[x-1])
            if nums[x + k] in window:
                return True
            else:
                window.add(nums[x + k])
        return False
             
