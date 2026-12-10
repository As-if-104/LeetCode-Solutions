class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        # counter = {}

        # for num in nums:
        #     if num not in counter:
        #         counter[num] = 1
        #     else:
        #         counter[num] += 1
        
        # for num in counter:
        #     if counter[num] > 1:
        #         return num


        # Floyd's Cycle Detection -- Hare and Tortoise Algorithm
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        slow = fast = nums[0]

        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]

            if slow == fast:
                break
        
        slow = nums[0]
        while slow != fast:
            slow = nums[slow]
            fast = nums[fast]
        
        return slow