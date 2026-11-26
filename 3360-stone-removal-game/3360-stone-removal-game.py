class Solution:
    def canAliceWin(self, n: int) -> bool:
        for x in range(10, 0, -1):
            if x <= n:
                n -= x
            else:
                return x % 2 == 1
        return False