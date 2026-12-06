class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        graph = defaultdict(list)
        balance = defaultdict(int)

        for u, v in pairs:
            graph[u].append(v)
            balance[u] += 1
            balance[v] -= 1
        
        start = pairs[0][0]
        for node, b in balance.items():
            if b == 1:
                start = node
                break
        
        path = []
        stack = [start]

        while stack:
            node = stack[-1]

            if graph[node]:
                stack.append(graph[node].pop())
            else:
                path.append(stack.pop())
            
        path.reverse()

        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]