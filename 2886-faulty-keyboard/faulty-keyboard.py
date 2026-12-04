class Solution:
    def finalString(self, s: str) -> str:
        word = []

        for ch in s:
            if ch == 'i':
                word = word[::-1]
            else:
                word.append(ch)
        
        return "".join(word)