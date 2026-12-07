class Solution:
    def flipAndInvertImage(self, image: list[list[int]]) -> list[list[int]]:
        # return [[1 - x for x in row[::-1]] for row in image]

        for row in image:
            i, j = 0, len(row) - 1

            while i < j:
                if row[i] == row[j]:
                    row[i] ^= 1
                    row[j] ^= 1
                    
                i += 1
                j -= 1
            
            if i == j:
                row[i] ^= 1
        
        return image

        