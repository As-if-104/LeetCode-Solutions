class Solution:
    def shiftingLetters(self, s: str, shifts: list[list[int]]) -> str:
        n = len(s)
        diff = [0] * (n + 1)

        for start, end, direction in shifts:
             val = 1 if direction == 1 else -1
             diff[start] += val
             diff[end + 1] -= val
        
        chars = list(s)
        total = 0

        for i in range(n):
            total += diff[i]
            pos = ord(chars[i]) - ord('a')
            chars[i] = chr((total + pos) % 26 + ord('a'))
        
        return "".join(chars)
