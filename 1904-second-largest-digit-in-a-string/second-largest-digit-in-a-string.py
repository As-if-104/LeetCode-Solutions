class Solution:
    def secondHighest(self, s: str) -> int:
        # result = []

        # for ch in s:
        #     if ch.isdigit():
        #         result.append(ch)
        
        # result.sort()

        # for i in range(len(result) - 2, -1, -1):
        #     if result[i] < result[i + 1]:
        #         return int(result[i])
        
        # return -1

        first = second = -1

        for ch in s:
            if ch.isdigit():
                num = int(ch)

                if first < num:
                    second = first
                    first = num
                elif second < num < first:
                    second = num
        
        return second