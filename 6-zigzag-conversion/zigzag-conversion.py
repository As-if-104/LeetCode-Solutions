class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows == 1 or numRows >= len(s):
            return s
        
        rows = [''] * numRows
        cycle = 2 * numRows - 2

        for i, ch in enumerate(s):
            pos = i % cycle
            row = pos if pos < numRows else cycle - pos
            rows[row] += ch
        
        return "".join(rows)