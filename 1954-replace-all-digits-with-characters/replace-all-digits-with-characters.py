class Solution:
    def replaceDigits(self, s: str) -> str:
        characters = list(s)
        n = len(characters)

        for i in range(1, n, 2):
            characters[i] = chr(ord(characters[i - 1]) + int(characters[i]))
        
        return "".join(characters)