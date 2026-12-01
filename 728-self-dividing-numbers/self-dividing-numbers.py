class Solution:
    def selfDividingNumbers(self, left: int, right: int) -> list[int]:
        def dividesNumber(num):
            for ch in str(num):
                d = int(ch)
                if d == 0 or num % d != 0:
                    return False
            return True

        result = []

        for i in range(left, right + 1):
            if dividesNumber(i):
                result.append(i)
        
        return result
