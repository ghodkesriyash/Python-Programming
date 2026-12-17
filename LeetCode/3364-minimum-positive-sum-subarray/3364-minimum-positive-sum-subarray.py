class Solution:
    def minimumSumSubarray(self, nums: List[int], l: int, r: int) -> int:
        best = float('inf')
        n = len(nums)
        for i in range(l, r + 1):
            for j in range(n - i + 1):
                s = sum(nums[j:j+i])
                if 0 < s < best:
                    best = s
        return -1 if best == float('inf') else best