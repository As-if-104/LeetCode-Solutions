class Solution:
    def minOperations(self, nums: list[int], x: int) -> int:
        n = len(nums)
        target = sum(nums) - x

        if target < 0:
            return -1
        
        left = window = 0
        best = -1

        for right, value in enumerate(nums):
            window += value

            while window > target:
                window -= nums[left]
                left += 1
            
            if window == target:
                best = max(best, right - left + 1)
        
        return -1 if best == -1 else n - best 