class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        result = []
        n = len(nums)
        seen = set(nums)

        for i in range(1, n + 1):
            if i not in seen:
                result.append(i)
        
        return result