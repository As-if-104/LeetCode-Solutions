class Solution:
    def nthSuperUglyNumber(self, n: int, primes: list[int]) -> int:
        m = len(primes)
        dp = [1] * n
        pointers = [0] * m

        for i in range(1, n):
            candidates = [dp[pointers[j]] * primes[j] for j in range(m)]
            next_ugly = min(candidates)
            dp[i] = next_ugly

            for j in range(m):
                if candidates[j] == next_ugly:
                    pointers[j] += 1
        
        return dp[-1]
