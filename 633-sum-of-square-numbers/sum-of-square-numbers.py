class Solution:
    def judgeSquareSum(self, c: int) -> bool:
        # for a in range(int(math.sqrt(c)) + 1):
        #     for b in range(int(math.sqrt(c)) + 1):
        #         if a**2 + b**2 == c:
        #             return True
        
        # return False

        left, right = 0, int(c**0.5)

        while left <= right:
            square = left*left + right*right

            if square == c:
                return True
            elif square > c:
                right -= 1
            else:
                left += 1
        
        return False