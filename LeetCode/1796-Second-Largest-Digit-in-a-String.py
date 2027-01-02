class Solution:
    def secondHighest(self, s: str) -> int:
        l = sorted(set(int(x) for x in s if x.isdigit()))
        return l[-2] if len(l) >= 2 else -1