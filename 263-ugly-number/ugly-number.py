class Solution:
    def isUgly(self, n: int) -> bool:
        # if n <= 0:
        #     return False

        # if n == 1:
        #     return True

        # while n > 1:
        #     if n % 2 == 0:
        #         n //= 2
        #     elif n % 3 == 0:
        #         n //= 3
        #     elif n % 5 == 0:
        #         n //= 5
        #     else:
        #         return False
        
        # return True

        if n <= 0:
            return False
        
        for i in [2, 3, 5]:
            while n % i == 0:
                n //= i
        
        return n == 1
        
