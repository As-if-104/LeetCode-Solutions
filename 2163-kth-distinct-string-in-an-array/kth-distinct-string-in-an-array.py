class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        n = len(arr)
        result = []
        count = {}

        for ch in arr:
            if ch not in count:
                count[ch] = 1
            else:
                count[ch] += 1

        for ch in arr:
            if count[ch] == 1:
                result.append(ch)
        
        if len(result) >= k:
            return result[k - 1]
        else:
            return ""
        
