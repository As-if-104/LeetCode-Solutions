class Solution:
    def integerBreak(self, n: int) -> int:
        # if n == 2:
        #     return 1
        # if n == 3:
        #     return 2
        
        # if n % 3 == 0:
        #     return 3 ** (n // 3)
        # elif n % 3 == 1:
        #     return 3 ** ((n - 4) // 3) * 4
        # else:
        #     return 3 ** ((n - 2) // 3) * 2

        dp = [0] * (n + 1)
        dp[1] = 1

        for i in range(2, n + 1):
            for j in range(1, n):
                dp[i] = max(dp[i], j * (i - j), j * dp[i - j])
        
        return dp[n]