class UnionFind:
    def __init__(self, n: int):
        self.n = n
        self.parent = [i for i in range(n)]
        self.rank = [0] * n

    def find(self, x: int) -> int:
        if x == self.parent[x]:
            return x
        self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def unionByRank(self, x: int, y: int) -> None:
        parX, parY = self.find(x), self.find(y)

        if parX == parY:
            return

        if self.rank[parX] == self.rank[parY]:
            self.parent[parY] = parX
            self.rank[parX] += 1
        elif self.rank[parX] > self.rank[parY]:
            self.parent[parY] = parX
        else:
            self.parent[parX] = parY

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        uf = UnionFind(n)

        for a, b in pairs:
            uf.unionByRank(a, b)
        
        groups = defaultdict(list)
        for i in range(n):
            root = uf.find(i)
            groups[root].append(i)
        
        res = list(s)
        for indices in groups.values():
            chars = sorted(s[i] for i in indices)   # sorted characters
            indices.sort()                           # sorted positions
            for pos, ch in zip(indices, chars):
                res[pos] = ch

        return "".join(res)