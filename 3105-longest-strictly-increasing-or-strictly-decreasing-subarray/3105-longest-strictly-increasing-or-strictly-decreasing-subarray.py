class Solution:
    def longestMonotonicSubarray(self, nums: List[int]) -> int:
        acount = 0
        dcount = 0
        for x in range(len(nums)):
            y = x + 1
            temp1 = 0
            while y < len(nums) and nums[y] > nums[y - 1]:
                y += 1
                temp1 += 1
            acount = max(acount, temp1)
        for x in range(len(nums)):
            y = x + 1
            temp2 = 0
            while y < len(nums) and nums[y] < nums[y - 1]:
                y += 1
                temp2 += 1
            dcount = max(dcount, temp2)
        return max(acount, dcount) + 1