class Solution:
    def minInitialStrength(self, monsters: list[int], boosts: list[list[int]]) -> int:
        strength = 0
        powerup = {i: 0 for i in range(len(monsters)+1)}
        for i in range(len(boosts)):
            powerup[boosts[i][0]] += boosts[i][2]  
            powerup[boosts[i][1]+1] -= boosts[i][2]  
        
        for i in range(1, len(monsters)):  
            powerup[i] += powerup[i-1]
        
        for x in range(len(monsters)-1,-1,-1):
            if strength > 0:
                strength += monsters[x]
            else:
                strength = max(0, monsters[x] - powerup[x])
        return strength