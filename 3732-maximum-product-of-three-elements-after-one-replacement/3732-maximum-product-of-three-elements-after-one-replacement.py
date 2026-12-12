class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        order = sorted(range(len(nums)), key=lambda i: abs(nums[i]), reverse=True)
        a, b = nums[order[0]], nums[order[1]]
        return abs(a * b) * 100000