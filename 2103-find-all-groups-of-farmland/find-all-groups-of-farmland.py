class Solution:
    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
        rows, cols = len(land), len(land[0])
        res = []

        # for i in range(rows):
        #     for j in range(cols):
        #         if land[i][j]:
        #             x, y = i, j

        #             while x < rows and land[x][j]:
        #                 y = j

        #                 while y < cols and land[x][y]:
        #                     land[x][y] = 0
        #                     y += 1
                    
        #                 x += 1

        #             res.append([i, j, x - 1, y - 1])
        
        # return res

        for i in range(rows):
            for j in range(cols):
                if land[i][j] == 0:
                    continue
                if i > 0 and land[i - 1][j] == 1:
                    continue
                if j > 0 and land[i][j - 1] == 1:
                    continue
                
                r, c = i, j

                while r + 1 < rows and land[r + 1][j] == 1:
                    r += 1
                while c + 1 < cols and land[i][c + 1] == 1:
                    c += 1
            
                res.append([i, j, r, c])
        
        return res
                    