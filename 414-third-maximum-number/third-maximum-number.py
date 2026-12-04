class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        # if len(nums) <= 2:
        #     return max(nums)

        distinct = sorted(set(nums), reverse = True)

        if len(distinct) >= 3:
            return distinct[2]
        
        return distinct[0]
        
