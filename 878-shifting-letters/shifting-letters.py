class Solution:
    def shiftingLetters(self, s: str, shifts: list[int]) -> str:
        chars = list(s)
        n = len(chars)
        total = 0

        for i in range(n - 1, -1, -1):
            total = (total + shifts[i]) % 26

            pos = ord(chars[i]) - ord('a')

            chars[i] = chr((total + pos) % 26 + ord('a'))
        
        return "".join(chars)
