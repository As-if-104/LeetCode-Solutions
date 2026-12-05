class Solution:
    def maxRepeating(self, sequence: str, word: str) -> int:
        if word not in sequence:
            return 0
            
        max_k = len(sequence) // len(word)
        best = 0

        for k in range(1, max_k + 1):
            if word * k in sequence:
                best = k
            else:
                break
        
        return best