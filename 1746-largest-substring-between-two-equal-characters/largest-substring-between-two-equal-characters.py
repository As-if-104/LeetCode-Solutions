class Solution:
    def maxLengthBetweenEqualCharacters(self, s: str) -> int:
        ans = -1
        n = len(s)

        for left in range(n):
            for right in range(left + 1, n):
                if s[left] == s[right]:
                    ans = max(ans, right - left + 1 - 2)
        
        return ans
        