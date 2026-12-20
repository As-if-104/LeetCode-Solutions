class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        # n = len(nums)
        # answer = 0

        # for left in range(n):
        #     max_nums, min_nums = -math.inf, math.inf

        #     for right in range(left, n):
        #         max_nums = max(max_nums, nums[right])
        #         min_nums = min(min_nums, nums[right])

        #         answer += max_nums - min_nums
        
        # return answer

        # Time Complexity: O(n^2)
        # Space Complexity: O(1)

        # Using Monotonic Stack
        
        n, answer = len(nums), 0 
        stack = []
        
        # Find the sum of all the minimum.
        for right in range(n + 1):
            while stack and (right == n or nums[stack[-1]] >= nums[right]):
                mid = stack.pop()
                left = -1 if not stack else stack[-1]
                answer -= nums[mid] * (mid - left) * (right - mid)
            stack.append(right)

        # Find the sum of all the maximum.
        stack.clear()
        for right in range(n + 1):
            while stack and (right == n or nums[stack[-1]] <= nums[right]):
                mid = stack.pop()
                left = -1 if not stack else stack[-1]
                answer += nums[mid] * (mid - left) * (right - mid)
            stack.append(right)
        
        return answer