import math

class Solution:
    def maxLength(self, nums: List[int]) -> int:
        n = len(nums)
        best = 0
        for i in range(n):
            prod,g,l = 1,0,1
            for j in range(i,n):
                prod *= nums[j]
                g = math.gcd(g,nums[j])
                l = math.lcm(l,nums[j])
                if prod == g * l:
                    best = max(best,j-i+1)
        return best