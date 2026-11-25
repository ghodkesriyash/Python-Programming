from bisect import bisect_left

class Solution:
    def shadowPairs(self, nums: list[int]) -> int:
        count = 0
        stack = []                       

        for x in nums:
            while stack and stack[-1] > x:
                stack.pop()              
            count += bisect_left(stack, x)   
            stack.append(x)

        return count