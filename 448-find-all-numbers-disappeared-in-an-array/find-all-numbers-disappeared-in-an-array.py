class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        # result = []
        # n = len(nums)
        # seen = set(nums)

        # for i in range(1, n + 1):
        #     if i not in seen:
        #         result.append(i)
        
        # return result

        # Time Complexity -- O(n)
        # Space Complexity -- O(n)

        # n = len(nums)
        # i = 0

        # while i < n:
        #     correct = nums[i] - 1

        #     if nums[i] != nums[correct]:
        #         nums[i], nums[correct] = nums[correct], nums[i]
        #     else:
        #         i += 1
        
        # return [i + 1 for i in range(n) if nums[i] != i + 1]

        # Time Complexity: O(n)
        # Space Complexity: O(1)

        n = len(nums)

        for i in range(n):
            idx = abs(nums[i]) - 1
            if nums[idx] > 0:
                nums[idx] = -nums[idx]
        
        result = []
        for i in range(n):
            if nums[i] > 0:
                result.append(i + 1)
        
        return result