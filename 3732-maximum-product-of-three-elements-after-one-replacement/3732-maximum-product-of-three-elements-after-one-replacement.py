class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        abs_nums = sorted([abs(n) for n in nums], reverse = True)
        a, b = abs_nums[0], abs_nums[1]
        return abs(a * b) * 100000