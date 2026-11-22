class Solution:
    def checkString(self, s: str) -> bool:
        idx = -1
        for x in range(len(s)):
            if s[x] == 'b':
                idx = x
                break
        if idx == -1:
            return True
        if 'a' in s[idx:]:
            return False
        return True