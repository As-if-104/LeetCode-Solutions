class Solution:
    def maxLengthBetweenEqualCharacters(self, s: str) -> int:
        # ans = -1
        # n = len(s)

        # for left in range(n):
        #     for right in range(left + 1, n):
        #         if s[left] == s[right]:
        #             ans = max(ans, right - left + 1 - 2)
        
        # return ans

        firstIndex = {}
        ans = -1
        n = len(s)

        for i in range(n):
            if s[i] in firstIndex:
                ans = max(ans, i - firstIndex[s[i]] + 1 - 2)
            else:
                firstIndex[s[i]] = i
        
        return ans
        