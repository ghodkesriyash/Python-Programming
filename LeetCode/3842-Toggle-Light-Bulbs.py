class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        result = []
        for x in bulbs :
            status = bulbs.count(x) % 2
            if status == 1:
                result.append(x)
        return sorted(set(result))
