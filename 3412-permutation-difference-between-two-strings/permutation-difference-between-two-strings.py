class Solution:
    def findPermutationDifference(self, s: str, t: str) -> int:
        # m = len(s)
        # n = len(t)
        # total_sum = 0

        # for i in range(m):
        #     for j in range(n):
        #         if s[i] == t[j]:
        #             total_sum += abs(i - j)
        
        # return total_sum

        total_sum = 0

        for ch in s:
            total_sum += abs(s.index(ch) - t.index(ch))
        
        return total_sum
