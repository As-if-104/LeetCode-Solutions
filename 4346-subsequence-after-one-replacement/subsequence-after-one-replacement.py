class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        INF = float('inf')
        
        # pre[i] = earliest position in t where s[0..i] can be matched
        pre = [INF] * n
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j < m:
                pre[i] = j
                j += 1
            else:
                break  # rest impossible
        
        # 0 replacements
        if pre[n-1] != INF:
            return True
        
        # suf[i] = latest position in t where s[i..n-1] can be matched (start index)
        suf = [-INF] * n
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j >= 0:
                suf[i] = j
                j -= 1
            else:
                break
        
        # Try replacing index i
        for i in range(n):
            left = pre[i-1] if i > 0 else -1
            right = suf[i+1] if i < n-1 else m
            if left != INF and right != -INF and right - left >= 2:
                return True
        
        return False