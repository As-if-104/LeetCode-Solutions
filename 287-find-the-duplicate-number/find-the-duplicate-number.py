class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        counter = {}

        for num in nums:
            if num not in counter:
                counter[num] = 1
            else:
                counter[num] += 1
        
        for num in counter:
            if counter[num] > 1:
                return num