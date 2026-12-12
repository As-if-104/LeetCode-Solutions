class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        max_ending = nums[0]
        min_ending = nums[0]
        ans = nums[0]

        for i in range(1, len(nums)):
            num = nums[i]

            candidates = (num, max_ending * num, min_ending * num)
            new_max = max(candidates)
            new_min = min(candidates)

            max_ending = new_max
            min_ending = new_min

            ans = max(ans, max_ending)
        
        return ans