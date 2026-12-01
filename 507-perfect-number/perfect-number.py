class Solution:
    def checkPerfectNumber(self, num: int) -> bool:
        return num in (6, 28, 496, 8128, 33550336)

        # if num <= 1:
        #     return False

        # total = 1

        # for i in range(2, int(math.sqrt(num)) + 1):
        #     if num % i == 0:
        #         total += i
        #         partner = num // i
        #         if partner != i:
        #             total += partner
  
        # return num == total