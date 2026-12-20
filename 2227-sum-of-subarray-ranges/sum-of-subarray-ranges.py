class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        answer = 0

        for left in range(n):
            max_nums, min_nums = -math.inf, math.inf

            for right in range(left, n):
                max_nums = max(max_nums, nums[right])
                min_nums = min(min_nums, nums[right])

                answer += max_nums - min_nums
        
        return answer