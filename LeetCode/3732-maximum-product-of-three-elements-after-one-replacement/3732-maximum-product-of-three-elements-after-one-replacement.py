

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        m1 = m2 = 0  # largest and second largest absolute values
        for n in nums:
            a = abs(n)
            if a > m1:
                m1, m2 = a, m1
            elif a > m2:
                m2 = a
        return m1 * m2 * 100000