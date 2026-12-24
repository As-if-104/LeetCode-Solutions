class Solution:
    def bulbSwitch(self, n: int) -> int:
        if n == 0:
            return 0
        if n <= 3:
            return 1
        if n >= 4:
            return math.isqrt(n)