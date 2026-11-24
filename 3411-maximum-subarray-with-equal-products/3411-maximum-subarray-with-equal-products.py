import math

class Solution:
    def maxLength(self, nums: List[int]) -> int:
        n = len(nums)
        best = 0
        for i in range(n):
            for j in range(i + 1, n + 1):
                sub = nums[i:j]
                if math.prod(sub) == math.lcm(*sub) * math.gcd(*sub):
                    best = max(best, j - i)
        return best