class Solution:
    def countDigits(self, num: int) -> int:
        count = 0
        num_string = str(num)

        for ch in num_string:
            ch_int = int(ch)
            if num % ch_int == 0:
                count += 1
        
        return count