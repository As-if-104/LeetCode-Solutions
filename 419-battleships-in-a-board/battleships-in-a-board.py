class Solution:
    def countBattleships(self, board: list[list[str]]) -> int:
        row, col = len(board), len(board[0])
        count = 0

        for i in range(row):
            for j in range(col):
                if board[i][j] != 'X':
                    continue
                if i > 0 and board[i - 1][j] == 'X':
                    continue
                if j > 0 and board[i][j - 1] == 'X':
                    continue
                
                count += 1

        return count