class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        distinct = {}
        for i in s:
            if i in distinct:
                distinct[i] += 1
            else:
                distinct[i] = 1

        distinct_sorted = dict(sorted(distinct.items(), key=lambda item: item[1], reverse=True))

        result = 0
        while len(distinct_sorted) > k:
            result += distinct_sorted.popitem()[1]
        return result