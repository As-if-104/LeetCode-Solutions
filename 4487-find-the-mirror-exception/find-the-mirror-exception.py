class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        s = set(nums)

        for num in s:
            rev = int(str(num)[::-1])

            if rev not in s:
                return num

        return -1