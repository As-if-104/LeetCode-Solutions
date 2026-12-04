class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n = len(s)
        result = []

        for i in range(n // 2 + 1):
            if s[i] == s[n - i - 1]:
                result.append(i)
        
        if result:
            return min(result)
        else: 
            return -1