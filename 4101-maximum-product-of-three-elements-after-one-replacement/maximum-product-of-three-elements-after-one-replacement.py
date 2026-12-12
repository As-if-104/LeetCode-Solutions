class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # MAX_INT = 10**5
        # MIN_INT = -10**5

        # nums.sort()

        # a, b = nums[0], nums[1]
        # x, y = nums[-2], nums[-1]

        # pairs = [a*b, a*y, x*y]

        # max_pair = max(pairs)
        # min_pair = min(pairs)

        # return max(max_pair * MAX_INT, max_pair * MIN_INT, min_pair * MAX_INT, min_pair * MIN_INT)

        MAX1 = MAX2 = float('-inf')
        MIN1 = MIN2 = float('inf')

        for num in nums:
            if num > MAX1:
                MAX1, MAX2 = num, MAX1
            elif num > MAX2:
                MAX2 = num
            if num < MIN1:
                MIN1, MIN2 = num, MIN1
            elif num < MIN2:
                MIN2 = num
        
        comparison = (abs(MIN1 * MIN2), abs(MIN1 * MAX1), abs(MAX1 * MAX2))

        return max(comparison) * pow(10, 5)

        