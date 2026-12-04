class UnionFind:
    def __init__(self, n:int):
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
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        n = len(isConnected)
        uf = UnionFind(n)
        provinces = n

        for i in range(n):
            for j in range(i+1, n):
                if isConnected[i][j] == 1:
                    if uf.find(i) != uf.find(j):
                        uf.UnionByRank(i, j)
                        provinces -= 1
        
        return provinces
        