class Solution:
    def secondHighest(self, s: str) -> int:
        l = [int(d) for d in "9876543210" if d in s]
        return l[1] if len(l) > 1 else -1