class Solution:
    def countWords(self, words1: list[str], words2: list[str]) -> int:
        count_words1 = {}
        count_words2 = {}
        result = []

        for ch in words1:
            if ch not in count_words1:
                count_words1[ch] = 1
            else:
                count_words1[ch] += 1
        
        for ch in words2:
            if ch not in count_words2:
                count_words2[ch] = 1
            else:
                count_words2[ch] += 1
        
        for ch in count_words1:
            if ch in count_words2:
                if count_words1[ch] == 1 and count_words2[ch] == 1:
                    result.append(ch)
        
        return len(result)