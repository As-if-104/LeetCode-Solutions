class Solution:
    def numSquares(self, n: int) -> int:
        # dp = [0] + [float('inf')] * n

        # squares = [j * j for j in range(1, int(n**0.5) + 1)]

        # for i in range(1, n + 1):
        #     for s in squares:
        #         if s > i:
        #             break
                
        #         dp[i] = min(dp[i], dp[i - s] + 1)
        
        # return dp[n]

        def isSquareRoot(num):
            return isqrt(num) ** 2 == num
        
        if isSquareRoot(n):
            return 1
        
        m = n
        while m % 4 == 0:
            m //= 4
        if m % 8 == 7:
            return 4
        
        for i in range(1, isqrt(n) + 1):
            if isSquareRoot(n - i * i):
                return 2
        
        return 3