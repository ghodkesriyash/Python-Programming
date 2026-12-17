class Solution:
    def nearestDrone(self, drones: list[list[int]], target: list[int]) -> int:
        best_dist = float('inf')
        best_idx = -1
        for i in range(len(drones)):
            d = abs(drones[i][0] - target[0]) + abs(drones[i][1] - target[1])
            if d <= drones[i][2] and d < best_dist:
                best_dist = d
                best_idx = i
        return best_idx