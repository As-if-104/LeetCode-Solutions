class Solution:
    def findDuplicates(self, nums: list[int]) -> list[int]:
        counter = {}
        for num in nums:
            if num in counter:
                counter[num] += 1
            else:
                counter[num] = 1

        result = set()
        for num in nums:
            if counter[num] == 2:
                result.add(num)
        
        return list(result)
