class Solution:
    def minimizeSum(self, nums: List[int]) -> int:
        temp = sorted(nums)
        n = len(temp)
        return min(temp[n-3] - temp[0],
                   temp[n-2] - temp[1],
                   temp[n-1] - temp[2])