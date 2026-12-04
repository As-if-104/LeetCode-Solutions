class UnionFind:
    def __init__(self, n: int):
        self.n = n
        self.par = [i for i in range(n)]
        self.rank = [0] * n

    def find(self, x: int) -> int:
        if x == self.par[x]:
            return x
        self.par[x] = self.find(self.par[x])
        return self.par[x]

    def UnionByRank(self, a: int, b: int) -> None:
        parA = self.find(a)
        parB = self.find(b)

        if parA == parB:
            return

        if self.rank[parA] == self.rank[parB]:
            self.par[parB] = parA
            self.rank[parA] += 1
        elif self.rank[parA] > self.rank[parB]:
            self.par[parB] = parA
        else:
            self.par[parA] = parB

class Solution:
    def findRedundantConnection(self, edges: list[list[int]]) -> list[int]:
        n = len(edges)
        uf = UnionFind(n + 1)

        for u, v in edges:
            if uf.find(u) == uf.find(v):
                return [u, v]
            
            uf.UnionByRank(u, v)
        
        return []
        