class Solution:
    def countSquares(self, matrix: list[list[int]]) -> int:
        count = 0
        row, col = len(matrix), len(matrix[0])
        dp = [[0] * (col + 1) for _ in range(row + 1)]

        for i in range(row):
            for j in range(col):
                if matrix[i][j]:
                    dp[i + 1][j + 1] = min(dp[i + 1][j], dp[i][j + 1], dp[i][j]) + 1
                    count += dp[i + 1][j + 1]
        
        return count