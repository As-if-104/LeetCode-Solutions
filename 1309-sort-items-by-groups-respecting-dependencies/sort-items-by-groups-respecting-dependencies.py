class Solution:
    def topologicalSorting(self, graph, indeg, nodes):
            queue = deque([u for u in nodes if indeg[u] == 0])
            order = []

            while queue:
                top = queue.popleft()
                order.append(top)

                for nei in graph[top]:
                    indeg[nei] -= 1
                    if indeg[nei] == 0:
                        queue.append(nei)
            
            return order

    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1
        
        itemGraph = [[] for _ in range(n)]
        itemIndeg = [0] * n
        groupGraph = [[] for _ in range(m)]
        groupIndeg = [0] * m

        for i in range(n):
            for b in beforeItems[i]:
                itemGraph[b].append(i)
                itemIndeg[i] += 1
            
                gb, gi = group[b], group[i]
                if gb != gi:
                    groupGraph[gb].append(gi)
                    groupIndeg[gi] += 1
        
        itemOrder = self.topologicalSorting(itemGraph, itemIndeg, range(n))
        groupOrder = self.topologicalSorting(groupGraph, groupIndeg, range(m))

        if len(itemOrder) != n or len(groupOrder) != m:
            return []
        
        itemsInGroup = [[] for _ in range(m)]
        for item in itemOrder:
            itemsInGroup[group[item]].append(item)
        
        result = []
        for g in groupOrder:
            result.extend(itemsInGroup[g])
        
        return result