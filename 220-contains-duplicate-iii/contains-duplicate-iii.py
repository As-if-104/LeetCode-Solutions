class Solution:
    def containsNearbyAlmostDuplicate(self, nums: list[int], indexDiff: int, valueDiff: int) -> bool:
        # n = len(nums)

        # for i in range(n):
        #     for j in range(n):
        #         if i != j and abs(i - j) <= indexDiff and abs(nums[i] - nums[j]) <= valueDiff:
        #             return True
        
        # return False

        if valueDiff < 0:
            return False
        
        buckets = {}
        bucket_size = valueDiff + 1

        def bucketId(x: int) -> int:
            return x // bucket_size

        for i, num in enumerate(nums):
            b = bucketId(num)

            if b in buckets:
                return True
            if b - 1 in buckets and abs(num - buckets[b - 1]) <= valueDiff:
                return True
            if b + 1 in buckets and abs(num - buckets[b + 1]) <= valueDiff:
                return True
            
            buckets[b] = num

            if i >= indexDiff:
                del buckets[bucketId(nums[i - indexDiff])]
        
        return False