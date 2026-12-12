class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        MAX_INT = 10**5
        MIN_INT = -10**5

        nums.sort()

        a, b = nums[0], nums[1]
        x, y = nums[-2], nums[-1]

        pairs = [a*b, a*y, x*y]

        max_pair = max(pairs)
        min_pair = min(pairs)

        return max(max_pair * MAX_INT, max_pair * MIN_INT, min_pair * MAX_INT, min_pair * MIN_INT)