class Solution:
    def sum_of_squares(self, n: int) -> int:
        total = 0

        while n > 0:
            digit = n % 10
            total += digit * digit
            n //= 10
        
        return total
        
    def isHappy(self, n: int) -> bool:
        # while n != 1 and n != 4:
        #     n = sum(int(d) ** 2 for d in str(n))
        
        # return n == 1

        slow = n
        fast = self.sum_of_squares(n)

        while fast != 1 and slow != fast:
            slow = self.sum_of_squares(slow)
            fast = self.sum_of_squares(self.sum_of_squares(fast))
        
        return fast == 1
