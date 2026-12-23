class Solution:
    def numSub(self, s: str) -> int:
        MOD = 10**9 + 7
        streak = 0
        total = 0

        for ch in s:
            if ch == '1':
                streak += 1
                total += streak
            else:
                streak = 0
        
        return total % MOD