class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        counter = {}

        for ch in s:
            if ch in counter:
                counter[ch] += 1
            else:
                counter[ch] = 1
        
        freq = sorted(counter.values())

        extra = max(0, len(freq) - k)

        total = 0

        for i in range(extra):
            total += freq[i]
        
        return total



