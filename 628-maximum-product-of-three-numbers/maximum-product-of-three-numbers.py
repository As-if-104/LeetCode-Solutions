class Solution:
    def maximumProduct(self, nums: list[int]) -> int:
        nums.sort()

        a, b, c = nums[0], nums[1], nums[-1]
        x, y, z = nums[-1], nums[-2], nums[-3]

        return max(a*b*c, x*y*z)
