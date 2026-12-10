class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        # result = []
        # n = len(nums)
        # seen = set(nums)

        # for i in range(1, n + 1):
        #     if i not in seen:
        #         result.append(i)
        
        # return result

        n = len(nums)
        i = 0

        while i < n:
            correct = nums[i] - 1

            if nums[i] != nums[correct]:
                nums[i], nums[correct] = nums[correct], nums[i]
            else:
                i += 1
        
        return [i + 1 for i in range(n) if nums[i] != i + 1]