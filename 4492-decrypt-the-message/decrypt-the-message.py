class Solution:
    def decryptMessage(self, s: str) -> str:
        result = []

        for token in s.split():
            word, key = token.split('#')
            shift = int(key) % 26

            decrypted = [
                chr((ord(ch) - ord('a') - shift) % 26 + ord('a')) for ch in word
            ]

            result.append(''.join(decrypted))
        
        return " ".join(result)

