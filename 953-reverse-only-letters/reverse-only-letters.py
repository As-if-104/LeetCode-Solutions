class Solution:
    def reverseOnlyLetters(self, s: str) -> str:
        letters = [ch for ch in s if ch.isalpha()]
        ans = []

        for ch in s:
            if ch.isalpha():
                ans.append(letters.pop())
            else:
                ans.append(ch)
        
        return "".join(ans)