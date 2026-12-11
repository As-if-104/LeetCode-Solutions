class Solution:
    def isHappy(self, n: int) -> bool:
        while n != 1 and n != 4:
            n = sum(int(d) ** 2 for d in str(n))
        
        return n == 1