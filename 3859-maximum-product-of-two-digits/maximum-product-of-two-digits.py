class Solution:
    def maxProduct(self, n: int) -> int:
        digits = sorted(str(n))

        return int(digits[-1]) * int(digits[-2])
        
        # max_product = 1
        # n_string = str(n)

        # for ch in n_string:
        #     ch_int = int(ch)
        #     max_product = max(max_product, ch_int * ch_int)
        
        # return max_product