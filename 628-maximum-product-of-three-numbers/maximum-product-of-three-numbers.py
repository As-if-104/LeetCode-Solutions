class Solution:
    def maximumProduct(self, nums: list[int]) -> int:
        # nums.sort()

        # a, b, c = nums[0], nums[1], nums[-1]
        # x, y, z = nums[-1], nums[-2], nums[-3]

        # return max(a*b*c, x*y*z)

        MAX1 = MAX2 = MAX3 = float('-inf')
        MIN1 = MIN2 = MIN3 = float('inf')

        for num in nums:
            if num > MAX1:
                MAX1, MAX2, MAX3 = num, MAX1, MAX2
            elif num > MAX2:
                MAX2, MAX3 = num, MAX2
            elif num > MAX3:
                MAX3 = num
            
            if num < MIN1:
                MIN1, MIN2, MIN3 = num, MIN1, MIN3
            elif num < MIN2:
                MIN2, MIN3 = num, MIN2
            elif num < MIN3:
                MIN3 = num
            
        return max(MAX1 * MAX2 * MAX3, MIN1 * MIN2 * MAX1)

