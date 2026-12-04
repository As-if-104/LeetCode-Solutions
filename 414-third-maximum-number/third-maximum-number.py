class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        # if len(nums) <= 2:
        #     return max(nums)

        # distinct = sorted(set(nums), reverse = True)

        # if len(distinct) >= 3:
        #     return distinct[2]
        
        # return distinct[0]

        first = second = third = float('-inf')

        for x in nums:
            if x == first or x == second or x == third:
                continue
            
            if x > first:
                third, second, first = second, first, x
            elif x > second:
                third, second = second, x
            elif x > third:
                third = x
        
        return third if third != float('-inf') else first


        
