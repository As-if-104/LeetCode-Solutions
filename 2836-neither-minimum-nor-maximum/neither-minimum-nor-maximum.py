class Solution:
    def findNonMinOrMax(self, nums: List[int]) -> int:
        minValue = min(nums)
        maxValue = max(nums)

        for x in nums:
            if x != minValue and x != maxValue:
                return x
        
        return -1