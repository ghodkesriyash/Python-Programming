class Solution:
    def maxDifference(self, nums: list[int]) -> int:
        n = len(nums)
        f = [0] * (n + 1)
        for i in range(n - 1, -1, -1):
            best = float('-inf')
            s = nums[i]
            best = max(best, s - f[i + 1] if s % 3 == 0 else s + f[i + 1])
            if i + 1 < n:
                s = nums[i] + nums[i + 1]
                best = max(best, s - f[i + 2] if s % 3 == 0 else s + f[i + 2])
            f[i] = best
        return f[0]