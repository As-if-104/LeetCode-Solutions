class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        n = len(nums)
        m = len(operations)

        pos = {x: i for i, x in enumerate(nums)}

        for x, y in operations:
            index = pos[x]
            nums[index] = y
            pos.pop(x)
            pos[y] = index
        
        return nums

                