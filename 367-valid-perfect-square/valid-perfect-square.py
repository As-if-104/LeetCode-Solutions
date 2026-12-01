class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        low, high = 1, num 

        while low <= high:
            mid = (low + high) // 2
            square = mid * mid

            if square == num:
                return True
            elif square > num:
                high = mid - 1
            else:
                low = mid + 1
        
        return False