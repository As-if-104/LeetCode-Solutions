class Solution:
    def maxProduct(self, n: int) -> int:
        # digits = sorted(str(n))

        # return int(digits[-1]) * int(digits[-2])

        max1 = 0
        max2 = 0
        n_string = str(n)

        for ch in n_string:
            ch_int = int(ch)

            if ch_int >= max1:
                max2 = max1
                max1 = ch_int
            elif ch_int >= max2:
                max2 = ch_int
        
        max_product = max1 * max2
        
        return max_product