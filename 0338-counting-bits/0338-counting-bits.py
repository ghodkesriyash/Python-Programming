class Solution:
    def countBits(self, n: int) -> list[int]:
        ans = [0]
        for i in range(1, n + 1):
            ans.append(ans[i // 2] + i % 2)
        return ans