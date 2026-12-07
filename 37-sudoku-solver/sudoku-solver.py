class Solution:
    def solveSudoku(self, board: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        # def is_valid(row, col, d):
        #     # Check the Row
        #     for c in range(9):
        #         if board[row][c] == d:
        #             return False
            
        #     # Check the Column
        #     for r in range(9):
        #         if board[r][col] == d:
        #             return False

        #     #Check the Sub-Box
        #     box_row = (row // 3) * 3
        #     box_col = (col // 3) * 3

        #     for r in range(box_row, box_row + 3):
        #         for c in range(box_col, box_col + 3):
        #             if board[r][c] == d:
        #                 return False
            
        #     return True

        # def backtrack():
        #     for row in range(9):
        #         for col in range(9):
        #             if board[row][col] == '.':
        #                 for d in '123456789':
        #                     if is_valid(row, col, d):
        #                         board[row][col] = d

        #                         if backtrack():
        #                             return True
                                
        #                         board[row][col] = '.'   
        #                 return False
        #     return True
        
        # backtrack()
        
        # Bitmask for each row, col, box: bit d set means digit d+1 is used
        rows = [0] * 9
        cols = [0] * 9
        boxes = [0] * 9
        empty = []  # list of (row, col)

        # Initialize masks from the given board
        for r in range(9):
            for c in range(9):
                if board[r][c] != '.':
                    d = int(board[r][c]) - 1  # 0..8
                    bit = 1 << d
                    b = (r // 3) * 3 + (c // 3)
                    rows[r] |= bit
                    cols[c] |= bit
                    boxes[b] |= bit
                else:
                    empty.append((r, c))

        FULL = (1 << 9) - 1  # 0b111111111

        def backtrack():
            if not empty:
                return True

            # --- MRV: find the empty cell with fewest candidates ---
            best_idx = -1
            best_mask = 0
            best_count = 10
            for i, (r, c) in enumerate(empty):
                b = (r // 3) * 3 + (c // 3)
                used = rows[r] | cols[c] | boxes[b]
                available = FULL & ~used          # bits of usable digits
                cnt = available.bit_count()
                if cnt < best_count:
                    best_count = cnt
                    best_idx = i
                    best_mask = available
                    if cnt == 1:                  # can't do better
                        break

            if best_count == 0:                   # dead end
                return False

            r, c = empty[best_idx]
            b = (r // 3) * 3 + (c // 3)

            # Remove this cell from the list (swap with last for O(1) removal)
            empty[best_idx] = empty[-1]
            empty.pop()

            # Try each candidate digit
            mask = best_mask
            while mask:
                low = mask & -mask                # lowest set bit
                mask ^= low
                d = low.bit_length() - 1          # digit index 0..8
                digit = str(d + 1)

                # Place
                board[r][c] = digit
                rows[r] |= low
                cols[c] |= low
                boxes[b] |= low

                if backtrack():
                    return True

                # Undo
                board[r][c] = '.'
                rows[r] ^= low
                cols[c] ^= low
                boxes[b] ^= low

            # Put cell back before returning False (important!)
            empty.append((r, c))
            return False

        backtrack()