from collections import Counter

class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        count = Counter(arr)
        distinct = [x for x in arr if count[x] == 1]
        return distinct[k - 1] if k <= len(distinct) else ""