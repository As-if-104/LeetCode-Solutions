class Solution:
    def findPermutationDifference(self, s: str, t: str) -> int:
        # total_sum = 0
        # used = [False] * len(s)

        # for i in range(len(s)):
        #     for j in range(len(t)):
        #         if not used[j] and s[i] == t[j]:
        #             total_sum += abs(i - j)
        #             used[j] = True
        #             break
        
        # return total_sum

        pos = {}

        for i, ch in enumerate(t):
            pos.setdefault(ch, []).append(i)
        
        used = {}
        total_sum = 0

        for i, ch in enumerate(s):
            k = used.get(ch, 0)
            total_sum += abs(i - pos[ch][k])
            used[ch] = k + 1
        
        return total_sum