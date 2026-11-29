class Solution:
    def countValidStrings(self, n: int, k: int) -> int:
        MOD = 10**9 + 7

        # total = 1

        # for i in range(k):
        #     for j in range(i, n, k):
        #         if j == i:
        #             total = (total * 26) % MOD
        #         else:
        #             total = (total * 25) % MOD
        
        # return total

        ans = pow(26, k, MOD) * pow(25, n - k, MOD)
        return ans % MOD
