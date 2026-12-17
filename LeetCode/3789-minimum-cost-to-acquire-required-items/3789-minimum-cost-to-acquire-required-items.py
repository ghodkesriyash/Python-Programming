class Solution:
    def minimumCost(self, cost1: int, cost2: int, costBoth: int, need1: int, need2: int) -> int:
        cost = min(costBoth,cost1+cost2) * min(need1,need2)
        if need1 < need2:
            cost += (need2 - need1) * min(cost2,costBoth)
        else:
            cost += (need1 - need2) * min(cost1,costBoth)
        return cost