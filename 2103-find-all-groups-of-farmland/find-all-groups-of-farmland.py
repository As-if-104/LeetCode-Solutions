class Solution:
    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
        rows, cols = len(land), len(land[0])
        res = []

        for i in range(rows):
            for j in range(cols):
                if land[i][j]:
                    x, y = i, j

                    while x < rows and land[x][j]:
                        y = j

                        while y < cols and land[x][y]:
                            land[x][y] = 0
                            y += 1
                    
                        x += 1

                    res.append([i, j, x - 1, y - 1])
        
        return res