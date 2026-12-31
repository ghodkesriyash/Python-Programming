class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        degrees = [0] * int(len(edges) + 2)
        for  u,v in edges:
            degrees[u] += 1
            if degrees[u] == len(edges):
                return u
            degrees[v] += 1
            if degrees[v] == len(edges):
                return v
        