class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums = list(map(abs, nums))
        nums.sort(reverse=True)
        if nums[1] == 0:
            return 0
        return abs(nums[0] * nums[1] * 10**5)