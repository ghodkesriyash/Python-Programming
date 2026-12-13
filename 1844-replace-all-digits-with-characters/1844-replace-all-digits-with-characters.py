class Solution:
    def replaceDigits(self, s: str) -> str:
        alpha = "abcdefghijklmnopqrstuvwxyz"
        res = list(s)
        for i in range(0, len(s) - 1, 2):
            res[i + 1] = alpha[alpha.index(s[i]) + int(s[i + 1])]
        return "".join(res)