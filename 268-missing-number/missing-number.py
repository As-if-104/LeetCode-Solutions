class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        total = sum(nums)
        n = len(nums)

        total_sum_nums = (n * (n + 1)) // 2

        return abs(total - total_sum_nums)