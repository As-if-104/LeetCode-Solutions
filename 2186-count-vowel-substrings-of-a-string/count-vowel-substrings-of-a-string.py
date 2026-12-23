class Solution:
    def countVowelSubstrings(self, word: str) -> int:
        # vowels = set('aeiou')
        # n = len(word)
        # count = 0

        # for i in range(n):
        #     seen = set()

        #     for j in range(i, n):
        #         if word[j] not in vowels:
        #             break
                    
        #         seen.add(word[j])

        #         if len(seen) == 5:
        #             count += 1
        
        # return count

        last = {v: -1 for v in "aeiou"}   # latest index of each vowel
        bad = -1                          # latest consonant index
        count = 0

        for j, ch in enumerate(word):
            if ch in last:
                last[ch] = j
                count += max(0, min(last.values()) - bad)
            else:
                bad = j                   # starts must now come after j

        return count