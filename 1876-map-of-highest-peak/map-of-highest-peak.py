class Solution:
    def highestPeak(self, isWater: list[list[int]]) -> list[list[int]]:
        row, col = len(isWater), len(isWater[0])
        height = [[-1] * col for _ in range(row)]
        queue = deque()

        for i in range(row):
            for j in range(col):
                if isWater[i][j] == 1:
                    height[i][j] = 0
                    queue.append((i, j))
        
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        while queue:
            x, y = queue.popleft()

            for dx, dy in directions:
                nx, ny = x + dx, y + dy
            
                if 0 <= nx < row and 0 <= ny < col and height[nx][ny] == -1:
                    height[nx][ny] = height[x][y] + 1
                    queue.append((nx, ny))

        return height