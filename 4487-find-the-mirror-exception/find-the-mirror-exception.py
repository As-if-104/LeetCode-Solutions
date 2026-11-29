class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        # s = set(nums)

        # for num in s:
        #     rev = int(str(num)[::-1])

        #     if rev not in s:
        #         return num

        # return -1

        def reverse(num):
            reversed = 0

            while num > 0:
                reversed = (reversed * 10) + (num % 10)
                num //= 10
            
            return reversed
        
        unique = set(nums)

        for num in nums:
            if reverse(num) not in unique:
                return num
        
        return -1