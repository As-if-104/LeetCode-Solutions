class UnionFind:
    def __init__(self, n: int):
        self. n = n
        self.par = [i for i in range(n)]
        self.rank = [0] * n
    
    def find(self, x: int) -> int:
        if x == self.par[x]:
            return x
        self.par[x] = self.find(self.par[x])
        return self.par[x]
    
    def unionByRank(self, a: int, b: int) -> None:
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
    def friendRequests(self, n: int, restrictions: List[List[int]], requests: List[List[int]]) -> List[bool]:
        uf = UnionFind(n)
        result = []

        for u, v in requests:
            ru, rv = uf.find(u), uf.find(v)

            if ru == rv:
                result.append(True)
                continue
            
            canMerge = True
            for x, y in restrictions:
                rx, ry = uf.find(x), uf.find(y)

                if (ru == rx and rv == ry) or (ru == ry and rv == rx):
                    canMerge = False
                    break
            
            if canMerge:
                uf.unionByRank(ru, rv)
                result.append(True)
            else:
                result.append(False)
        
        return result