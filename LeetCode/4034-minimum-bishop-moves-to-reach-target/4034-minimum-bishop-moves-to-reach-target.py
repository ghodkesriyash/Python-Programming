class Solution:
    def minBishopMoves(self, source: list[int], target: list[int]) -> int:
        def check_color(curr):
            if (curr[0] % 2 == 0 and curr[1] % 2 == 1):
                return True
            elif (curr[0] % 2 == 1 and curr[1] % 2 == 0):
                return True
            else:
                return False
                
        if check_color(source) != check_color(target):
            return -1
        else:
            if target == source:
                return 0
            elif source[0] + source[1] == target[0] + target[1]:
                return 1
            elif source[0] - source[1] == target[0] - target[1]:
                return 1
            else:
                return 2 