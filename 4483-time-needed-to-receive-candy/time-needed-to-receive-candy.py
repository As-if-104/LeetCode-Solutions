class Solution:
    def candyDistribution(self, numAdults: int, numChildren: int) -> int:
        adults = numAdults
        children = numChildren + 1
        time = 0

        while True:
            children_share = 8 + max(0, 4 - adults)

            if children <= children_share:
                return time
            
            children -= children_share
            adults = max(0, adults - 4)
            time += 5